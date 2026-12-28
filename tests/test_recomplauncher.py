import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from dekuforge import recomplauncher as managed
from dekuforge.core import ROOT


class RecompLauncherTests(unittest.TestCase):
    def test_managed_setup_reuses_the_same_copy_and_writes_receipt_only_after_success(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(managed, "ROOT", Path(folder).resolve()):
            receipt = managed.ROOT / "ready.json"
            archive = SimpleNamespace(index_sha256="a" * 64, path=managed.ROOT / "local-copy.nup", size=123)
            with (patch.object(managed, "input_archive", return_value=archive),
                  patch.object(managed.subprocess, "run") as tools,
                  patch("dekuforge.independent_engine.build", side_effect=RuntimeError("build failed")) as build):
                with self.assertRaisesRegex(RuntimeError, "build failed"):
                    managed.prepare(archive.path, receipt)
                self.assertFalse(receipt.exists())
                build.side_effect = None
                managed.prepare(archive.path, receipt)
                self.assertTrue(receipt.is_file())
                with patch.object(managed, "prepared_game", return_value=archive.path):
                    managed.prepare(archive.path, receipt)
                self.assertEqual(build.call_count, 2)
                self.assertEqual(tools.call_count, 2)

    def test_straight_to_game_requires_the_prepared_engine(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(managed, "build_output", return_value=Path(folder)):
            output = Path(folder)
            game = output / "DekuForgeGame.exe"
            game.touch()
            (output / ".dekuforge-native").touch()
            info = output / "dekuforge-build-info.json"
            with patch.object(managed, "launch_options", return_value={}):
                self.assertIsNone(managed.prepared_game("a" * 64))
                info.write_text(json.dumps({"engine_version": "older"}))
                self.assertIsNone(managed.prepared_game("a" * 64))
                info.write_text(json.dumps({"engine_version": managed.build_identity()["engine"]}))
                self.assertEqual(managed.prepared_game("a" * 64), game)

    def test_partial_settings_keep_hardware_tuning_and_explicit_profiles_win(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(managed, "ROOT", Path(folder).resolve()):
            game = managed.ROOT / "build/game.ini"
            game.parent.mkdir()
            shared = managed.ROOT / "settings.ini"
            shared.write_bytes(b"\xef\xbb\xbfvsync=1\n")
            managed.apply_settings(shared, game)
            self.assertEqual(game.read_bytes().splitlines(), [b"quality_preset=6", b"memory_budget=1", b"vsync=1"])
            game.write_bytes(b"auto_for=abcdef\nresolution=4\nvsync=0\nkey_a=69,0\n")
            managed.apply_settings(shared, game)
            self.assertEqual(game.read_bytes().splitlines(), [b"auto_for=abcdef", b"resolution=4", b"key_a=69,0", b"vsync=1"])
            shared.write_bytes(b"quality_preset=0\nresolution=2\n")
            managed.apply_settings(shared, game)
            self.assertEqual(game.read_bytes(), shared.read_bytes())

    def test_cheat_switches_match_the_runtime_and_keep_other_choices(self):
        config = json.loads((ROOT / "recomplauncher.json").read_text())
        switches = {s["id"]: s for s in config["settings"] if s["group"] == "Cheat Manager"}
        expected = {"cheats": "enable_cheats", "hearts": "auto-refill_hearts", "jumps": "unlimited_jumps"}
        for name, key in expected.items():
            row = switches[name]
            self.assertEqual(row["choices"][1]["set"], {key: "1"})
            self.assertEqual(row["choices"][0]["set"], row["defaults"])
            self.assertEqual(row["defaults"], {key: "0"})
            if name != "cheats":
                self.assertEqual(row["when"], {"enable_cheats": "1"})
        with tempfile.TemporaryDirectory() as folder, patch.object(managed, "ROOT", Path(folder).resolve()):
            game = managed.ROOT / "build/game.ini"
            game.parent.mkdir()
            shared = managed.ROOT / "settings.ini"
            shared.write_bytes(b"enable_cheats=1\nauto-refill_hearts=1\n")
            managed.apply_settings(shared, game)
            self.assertIn(b"quality_preset=6", game.read_bytes())
            game.write_bytes(b"enable_cheats=0\nrefill_bombs=1\n")
            managed.apply_settings(shared, game)
            self.assertEqual(game.read_bytes().splitlines(), [b"refill_bombs=1", b"enable_cheats=1", b"auto-refill_hearts=1"])

    def test_manifest_uses_the_same_executable_and_supported_nup(self):
        config = json.loads((ROOT / "recomplauncher.json").read_text(encoding="utf-8"))
        self.assertEqual(config["prepare"]["program"], ["DekuForge.exe"])
        self.assertEqual(config["start"]["program"], config["prepare"]["program"])
        self.assertEqual(config["prepare"]["args"], ["--recomp-prepare", "--game={input:game}"])
        self.assertEqual(config["start"]["opens"], "game")
        self.assertEqual(config["start"]["args"], ["--recomp-play"])
        self.assertEqual(config["inputs"][0]["formats"], [{"type": "file", "extensions": ["nup"]}])
        self.assertIn(config["inputs"][0]["check"]["nup_build_id"],
                      (ROOT / "dekuforge/boot_profile.py").read_text(encoding="utf-8"))
        self.assertEqual(config["prepare"]["done"], ["{data}/dekuforge-ready.json"])
        self.assertEqual(config["config"][0]["file"], [{"path": "{data}/hookshot_options.ini"}])
