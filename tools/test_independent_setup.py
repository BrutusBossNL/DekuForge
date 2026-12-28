"""Run the native installer in an isolated folder without a game archive."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

BUILD_PYTHON_CHECK = """
import sys
import zlib

sys.path.insert(0, sys.argv[1])
from dekuforge.open_python_build import provision

provision()
from capstone import CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN, Cs

assert zlib.decompress(zlib.compress(b"DekuForge")) == b"DekuForge"
arm64 = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
assert [insn.mnemonic for insn in arm64.disasm(bytes.fromhex("1f2003d5"), 0)] == ["nop"]
"""


def main():
    from dekuforge import COMPONENTS
    from dekuforge.update_package import sha, validate_launcher_health, validate_package

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-tools", action="store_true")
    args = parser.parse_args()
    setup = ROOT/"build/releases/DekuForge-Setup.exe"
    assets = setup.parent
    version = COMPONENTS["launcher"]["version"]
    descriptor = json.loads((assets/"DekuForge-independent-release.json").read_text(encoding="utf-8"))
    package = descriptor["package"]
    update = assets/package["name"]
    assert update.suffix == ".dfupdate"
    assert update.stat().st_size == package["size"] and sha(update) == package["sha256"]
    assert validate_package(update)["components"] == COMPONENTS
    with (zipfile.ZipFile(assets/f"DekuForge-{version}-windows-x64.zip") as portable,
          zipfile.ZipFile(update) as updater):
        manifest = (ROOT/"recomplauncher.json").read_bytes()
        assert portable.read("recomplauncher.json") == manifest == (assets/"recomplauncher.json").read_bytes()
        assert portable.read("DekuForge.exe") == updater.read("DekuForge.exe")
    target = ROOT/"build"/f"independent-setup-{uuid.uuid4().hex[:8]}"
    flags = [] if args.with_tools else ["/SKIPTOOLS"]
    started = time.time()
    try:
        subprocess.run([str(setup), "/SILENT", "/NOLAUNCH", "/NOSHORTCUT", f"/DIR={target}", *flags],
                       check=True, timeout=1800 if args.with_tools else 600)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        # The native setup logs inside the chosen folder, never in the temp folder.
        for log in (target/"local/setup.log", target/"local/runtime-bootstrap.log"):
            if log.is_file() and log.stat().st_mtime >= started - 1:
                print(log.read_text(encoding="utf-8-sig", errors="replace"), file=sys.stderr, flush=True)
        raise
    workspaces = list(target.glob("local/setup-[0-9]*"))
    assert not workspaces, f"Setup left its workspace behind: {workspaces}"
    meta = json.loads((target/"local/setup-result.json").read_text(encoding="utf-8"))
    assert meta["success"] and meta["components"] == COMPONENTS and meta["tools_prepared"] == args.with_tools
    proof = json.loads((target/"local/launcher-selftest.json").read_text(encoding="utf-8"))
    validate_launcher_health(proof, COMPONENTS)
    assert (target/"DekuForge.exe").is_file() and (target/"DekuForge-Uninstall.exe").is_file()
    assert not (target/"dekuforge/stable_engine.py").exists()
    assert not list(target.rglob("DekuForgeGame.exe"))
    # Exercise the native entry point without a game. It must return Set Up
    # to the calling launcher, even when the optional video argument is used.
    env = dict(os.environ, RECOMPLAUNCHER="1", RECOMPLAUNCHER_DATA=str(target/"recompdata"))
    for extra in ([], ["--low-vram"]):
        missing = subprocess.run([str(target/"DekuForge.exe"), "--recomp-play", *extra],
                                 cwd=target, env=env, capture_output=True, timeout=60)
        assert missing.returncode == 1 and b"Run Set Up again" in missing.stdout + missing.stderr, missing
    if args.with_tools:
        config = json.loads((target/"local/open-engine-builder.json").read_text(encoding="utf-8"))
        assert config["enable_launcher_build"] and Path(config["toolchain"]).is_relative_to(target)
        python = target/"python"/COMPONENTS["python"]["id"]/"python.exe"
        subprocess.run([str(python), "-I", "-c", BUILD_PYTHON_CHECK, str(target)], check=True, timeout=300)
    print("Independent native setup accepted:", target, flush=True)


if __name__ == "__main__":
    main()
