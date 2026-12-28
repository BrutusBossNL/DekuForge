# Changelog

This is DekuForge's release history. Stable entries compare against the previous
published Stable, and Preview entries compare against the previous published
Preview. The linked tag comparisons include Experimental commits that landed
between those releases. Legacy releases are kept below for reference.

Add user-facing, build, tooling, CI and documentation changes under **Unreleased
(Experimental)** in the same PR or commit. Link related PRs and issues and name
their contributors and reporters. During release preparation, check the entire
same-channel tag range against this log and the GitHub release notes. For Stable,
also check the tested Preview commit and record exactly what carried over.

## Unreleased (Experimental)

### New

- None recorded.

### Patches (fixes)

- None recorded.

### Preview-to-Stable (tested)

- No new promotion.

### Thank you

- No additional PR or issue credits in this interval.

## v0.4.10-preview.3

[Changes since v0.4.9-preview.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.9-preview.1...v0.4.10-preview.3)

### New

- **RecompLauncher** now declares Straight to Game. After Set Up, Play starts the game directly. [#19](https://github.com/BrutusBossNL/DekuForge/issues/19)
- **Game Settings → Cheat Manager** exposes Enable cheats, Auto-refill hearts and Unlimited jumps. Open F1 in game for the full menu.
- **Game Settings → Video → Low VRAM mode** optionally requests 720p output, trims large textures, limits GPU buffer mirrors to 256 MiB and disables interpolation. Choose **Use game settings** to restore normal rendering on the next launch.
- **Catch choice** offers the game's usual result, bass, Hyrule Loach or the maximum size for the hooked fish.

### Patches (fixes)

- Partial settings from RecompLauncher preserve existing hardware tuning and unrelated game options. Direct play checks the engine installed beside the game before launch.
- Heart refill uses current health and capacity while Link is alive. Instant fish catch requests the normal landing transition. World markers now use the shared guest-call helper, fixing a Windows link failure.
- Managed game logs identify Low VRAM mode. Bounded logs keep the lowest presentation rate found in the scanned middle when space allows.
- Windows retries runtime activation for up to five seconds if the staged interpreter is briefly locked. Setup checks exercise direct Play with and without Low VRAM mode.
- Windows tests wait for asynchronous Play and use the real build path when the runner supplies a short TEMP alias.

### Preview-to-Stable (tested)

- Stable 0.4.9 promotes the previous Preview. This Preview uses engine `0.1.0-independent.17` and buildkit `0.3.0-independent.19`. Rebuild locally with your own supported 1.1.1 NUP. No game files are included.
- The [test notes](https://github.com/BrutusBossNL/DekuForge/blob/main/docs/INDEPENDENT_EVIDENCE.md) cover heart refill, native fishing checks and the Forest Temple test for [#16](https://github.com/BrutusBossNL/DekuForge/issues/16). A full fishing encounter and confirmation on the reported GPUs remain open.
- RecompLauncher normally installs Stable. Preview-only options need the Preview package and a compatible RecompLauncher beta listing. The Windows standalone launcher also offers the Preview channel.

### Thank you

- Thanks to [hammesmateus-sys](https://github.com/hammesmateus-sys) for [#19](https://github.com/BrutusBossNL/DekuForge/issues/19), [monkeydslick](https://github.com/monkeydslick) for [#16](https://github.com/BrutusBossNL/DekuForge/issues/16) and the three RecompLauncher players for the cheat and performance reports.

## v0.4.9 Stable

[Changes since v0.4.8](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.8...v0.4.9)

### New

- L3 starts a sprint directly. The regular dodge button keeps its usual behavior.

### Patches (fixes)

- The smaller black aura on explosive arrows and Deku seeds clears on release. The projectile still explodes on impact.

### Preview-to-Stable (tested)

- Promotes [v0.4.9-preview.1](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.9-preview.1) with identical launcher and runtime code. The native regression fixture covers sprint input and projectile release. Engine `0.1.0-independent.16` replaces `.15` on Stable. Rebuild locally to apply it. Buildkit stays at `0.3.0-independent.19`.
- Use **DekuForge-Setup.exe** on Windows or **Set Up** in RecompLauncher with your own supported 1.1.1 NUP. No game files are included. The new cheat and performance changes are for Preview testing.

### Thank you

- Thanks to the players who reported the L3 roll and lingering aura and everyone who tested Preview.

## v0.4.9-preview.1

[Changes since v0.4.8-preview.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.8-preview.1...v0.4.9-preview.1)

### New

- The localized adventure recap and share action remain available in Preview and are now promoted to Stable.

### Patches (fixes)

- Launcher reports retain selected recent video, slow-frame and Vulkan memory or device-fault messages from the middle of long game logs.

### Preview-to-Stable (tested)

- The same launcher behavior ships in Stable v0.4.8. Source checks and clean Windows setup verify launcher health, the checksummed updater and the RecompLauncher package.
- Preview keeps engine `0.1.0-independent.16` and buildkit `0.3.0-independent.19`. The open Radeon gameplay reports still require confirmation.

### Thank you

- Thanks to [monkeydslick](https://github.com/monkeydslick) for the diagnostic reports.

## v0.4.8 Stable

[Changes since v0.4.7](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.7...v0.4.8)

### New

- **Adventure recap.** Play opens an overview of the newest compatible save with story, side-quest and collectible progress in the launcher language. Continue starts the game.
- **Share progress.** Copy a localized completion message and a link to DekuForge on RecompLauncher.

### Patches (fixes)

- Launcher reports retain selected recent video, slow-frame and Vulkan memory or device-fault messages from the middle of long game logs.

### Preview-to-Stable (tested)

- Promotes the recap and sharing from v0.4.8-preview.1 and the tested launcher report improvement. Source checks and clean Windows setup verify launcher health, the checksummed updater and the RecompLauncher package.
- Stable keeps engine `0.1.0-independent.15` and buildkit `0.3.0-independent.19`. The open Radeon gameplay reports still require confirmation.

### Thank you

- Thanks to the OOT SW2SE and Boomerang Tracker contributors for documenting the save format, and to [monkeydslick](https://github.com/monkeydslick) for the diagnostic reports.

## v0.4.8-preview.1

[Changes since v0.4.7-preview.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.7-preview.1...v0.4.8-preview.1)

### New

- Open a localized adventure recap before launching the active Windows build.
  It reads the newest compatible save and shows story, side-quest and
  collectible progress. Continue uses the existing game launch path.
- Copy a localized completion message and the RecompLauncher link for sharing.
- The README badge opens DekuForge's RecompLauncher listing.

### Patches (fixes)

- Use a single Windows ZIP containing the RecompLauncher manifest. The in-app
  updater uses the separate checksummed payload ([#18](https://github.com/BrutusBossNL/DekuForge/issues/18)).

### Preview-to-Stable (tested)

- Stable 0.4.7 takes only the packaging fix. The adventure recap and sharing
  are in Preview after local save and launcher tests in all five supported
  languages. Radeon reports [#5](https://github.com/BrutusBossNL/DekuForge/issues/5),
  [#7](https://github.com/BrutusBossNL/DekuForge/issues/7),
  [#15](https://github.com/BrutusBossNL/DekuForge/issues/15),
  [#16](https://github.com/BrutusBossNL/DekuForge/issues/16), and
  [#17](https://github.com/BrutusBossNL/DekuForge/issues/17) remain open.

### Thank you

- Thanks to [ornellasdev](https://github.com/ornellasdev) for #18 and to the
  RecompLauncher contributors for the SDK.
- Thanks to the OOT SW2SE and Boomerang Tracker contributors for documenting
  the save format and progress fields.

## v0.4.7-preview.1

[Changes since v0.4.6-preview.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.6-preview.1...v0.4.7-preview.1)

### New

- Document that Stable only takes tested and confirmed fixes when the related
  issues and pull requests are closed. Unconfirmed fixes stay in Preview or
  Experimental. Changes without a release request ship through Experimental.
- Refresh build and release documentation for the public repository and the
  current independent Windows engine.

### Patches (fixes)

- L3 starts Link's sprint directly in both hold and toggle modes. It no
  longer sends a roll or dodge press. The regular button is unchanged.
- Shrink the black aura on bomb arrows and explosive Deku seeds and clear it
  when Link releases the projectile. Explosive impacts still use one bomb.

### Preview-to-Stable (tested)

- Preview only. Both fixes need gameplay confirmation before promotion.

### Thank you

- [BrutusBossNL] reported the L3 and aura behavior.

## v0.4.7 Stable

[Changes since v0.4.6](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.6...v0.4.7)

### New

- The README badge opens DekuForge's RecompLauncher listing.

### Patches (fixes)

- Publish a single Windows ZIP with `recomplauncher.json` next to
  `DekuForge.exe`. DekuForge's own updater downloads its checksummed
  `.dfupdate` asset by descriptor ([#18](https://github.com/BrutusBossNL/DekuForge/issues/18)).

### Preview-to-Stable (tested)

- Packaging-only backport to the 0.4.6 Stable source. The Windows package
  check verifies the manifest in the portable archive, updater inventory and
  clean installation. Engine and buildkit versions stay the same.

### Thank you

- Thanks to [ornellasdev](https://github.com/ornellasdev) for
  [#18](https://github.com/BrutusBossNL/DekuForge/issues/18) and to the
  RecompLauncher contributors.

## v0.4.6 Stable and v0.4.6-preview.1

Both tags use the same source.
[Stable changes since v0.4.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.1...v0.4.6) ·
[Preview changes since v0.4.5-preview.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.5-preview.1...v0.4.6-preview.1)

### New

- Add RecompLauncher Set Up and Play for Windows x64 with a supported player
  NUP, on-page display and frame pacing settings, and save backup paths.
- Ship a portable Windows package and release metadata alongside the existing
  standalone setup and in-app update files.
- Stable receives the native installer, clearer version labels and read-only
  GitHub report receipts already present in Preview.

### Patches (fixes)

- Reuse a completed local game build when the dump and build components match.
- Stable also receives the build progress, Capstone, German spelling and update
  fixes listed under v0.4.4-preview.2 and v0.4.5-preview.1, plus the CI checks
  introduced between those releases.

### Preview-to-Stable (tested)

- Promote the v0.4.5-preview.1 changes together with the RecompLauncher support.
  Both new tags require the same clean Windows installer and source checks.

### Thank you

- [sirtheta] submitted [#9], [#10], [#11] and [#13]. [Exposed77] and [EtaYorius]
  reported the build and installer problems ([#8], [#12]). [BrutusBossNL]
  reported the moved-installation update failure ([#14]).
- Thanks to [elripalda and the RecompLauncher contributors](https://github.com/elripalda/RecompLauncher/graphs/contributors)
  for the SDK and its documentation.

## v0.4.5-preview.1 · 2026-11-22

[Changes since v0.4.4-preview.2](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.4-preview.2...v0.4.5-preview.1) · [Release](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.5-preview.1)

### New

- Show the submitted GitHub title and body in a read-only receipt with **View on
  GitHub** and **New report** after confirmed direct submission.

### Patches (fixes)

- Recover from stale AV1 tool caches after an installation moves. Record tool
  output and retain subprocess exit status in filtered diagnostics ([#14]).
- Run clean Windows setup and tool provisioning on ready PRs and pushes as well
  as release tags. Consolidate duplicate source checks and update artifact
  upload to the Node.js 24 action.

### Preview-to-Stable (tested)

- Preview validation only. The [Windows setup and source checks](https://github.com/BrutusBossNL/DekuForge/actions/runs/44980406465)
  passed. The original updater from [#14] also upgraded an isolated relocated
  installation and preserved its test data.

### Thank you

- [BrutusBossNL] reported the update regression in [#14].

## v0.4.4-preview.2 · 2026-11-21

[Changes since v0.4.1-preview.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.1-preview.1...v0.4.4-preview.2) · [Release](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.4-preview.2)

### New

- Show the engine and game versions separately on Play and use the launcher
  version on the game startup screen.
- Source Experimental packages from `main`, also shipped in Stable 0.4.1.

### Patches (fixes)

- Replace the Windows setup's script bootstrap with native verification,
  extraction and runtime preparation following the Avira report ([#13], [#12]).
- Expand the build log and show measured progress and estimated time left ([#11]).
- Correct German umlauts ([#10]) and install the pinned Capstone wheel for
  translation ([#9], [#8]).
- Correct setup acceptance so its own result file is excluded from workspace
  cleanup checks. Verify zlib and Capstone on a clean installation.

### Preview-to-Stable (tested)

- Preview validation only. [Source checks and clean Windows setup with build
  tools](https://github.com/BrutusBossNL/DekuForge/actions/runs/44893695482)
  passed. This validation did not include an Avira rescan. Preview 1 was tagged
  for CI and was never published as a release.

### Thank you

- [sirtheta] submitted [#9], [#10], [#11] and [#13].
- [Exposed77] reported the missing build dependency in [#8].
- [EtaYorius] reported the installer detection in [#12] and provided a second
  build log in [#8].

## v0.4.1 · Stable · 2026-11-20

[Changes since v0.4.0](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.0...v0.4.1) · [Release](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.1)

### New

- Move the Experimental artifact source to the default `main` branch.

### Patches (fixes)

- Separate the README's features and performance measurements from known issues.

### Preview-to-Stable (tested)

- Retains the engine checkpoint from Stable 0.4.0 and Preview 0.4.1-preview.1.
  The Stable delta changes the update source and documentation. The
  [tagged Windows setup and build-tool checks](https://github.com/BrutusBossNL/DekuForge/actions/runs/44668777743)
  passed.

### Thank you

- No additional PR or issue credits in this Stable delta.

## v0.4.1-preview.1 and v0.4.0 Stable · 2026-11-19

These published versions use the same source commit.
[Preview changes since v0.4.0-preview.5](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.0-preview.5...v0.4.1-preview.1) ·
[Stable changes since v0.3.0 Legacy](https://github.com/BrutusBossNL/DekuForge/compare/v0.3.0...v0.4.0) ·
[Preview release](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.1-preview.1) ·
[Stable release](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.0)

### New

- Stable moves to the independent Windows build path with pinned GPL Hookshot.
  It carries forward the independent previews' launcher, local builder,
  controller support, runtime options, mods and cheats. The last NX2navi-based
  release stays available as Legacy.
- Retain up to ten Stable and fifteen Preview releases, with a permanent
  exception for v0.3.0 Legacy.

### Patches (fixes)

- Validate Vulkan host-memory imports against committed backing pages and
  receiving-buffer memory types ([#5]). Start reclaiming cached textures earlier
  under Windows Radeon commit pressure ([#7]).
- Restore the original Cheat Manager groups. Identify Experimental transitions
  as channel switches and show source-only previews as source downloads.

### Preview-to-Stable (tested)

- The release tags target the same source. Windows package checks passed and
  [scoped gameplay checks](docs/INDEPENDENT_EVIDENCE.md) were recorded.
  The RX 9070 XT reports in [#5] and [#7] still need a hardware retest.

### Thank you

- [Ripthorn] provided the Radeon crash reports [#5] and [#7] and the FSR report
  [#6] carried forward from the earlier releases.
- [vmpgninGIT] reported missing mod support in [#1], which the launcher carried
  forward. [BrutusBossNL] reported artwork, Frame Generation and setup issues
  [#2], [#3] and [#4] addressed along the migration path.

## Earlier independent previews

| Preview | Changes and validation | Thank you |
| --- | --- | --- |
| [v0.4.0-preview.5](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.0-preview.5) · 2026-11-19 | [Since preview.4](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.0-preview.4...v0.4.0-preview.5). Verify runtime downloads using Windows built-in cryptography. Published Windows installer. | No additional linked PR or issue in the delta. |
| [v0.4.0-preview.4](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.0-preview.4) · 2026-11-19 | [Since preview.3](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.0-preview.3...v0.4.0-preview.4). Fix Experimental ZIP handling and source line endings, and add clean-setup acceptance and diagnostic logging to release CI. | No additional linked PR or issue in the delta. |
| [v0.4.0-preview.3](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.0-preview.3) · 2026-11-19 | [Since the source preview](https://github.com/BrutusBossNL/DekuForge/compare/v0.4.0-preview.1...v0.4.0-preview.3). Add installable Windows packages, verified Preview and Experimental updates, world markers, black projectile auras and instant fishing. Repair local rebuild routing. Clean setup and isolated application update/downgrade were exercised. | No additional linked PR or issue in the delta. |
| [v0.4.0-preview.1](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.4.0-preview.1) · 2026-11-19 | First independent source preview. Adds local Hookshot builds, AV1 movies, shader/pipeline prewarming, packaged controller prompts, the independent Cheat Manager and crash diagnostics. Supports FSR 3.1 and a verified FSR 4 provisioning path. See [scoped evidence](docs/INDEPENDENT_EVIDENCE.md). | [Ripthorn] reported [#5] and [#6]. |

## Legacy releases

These releases used the NX2navi-based engine. Follow their release notes for
historical validation and limitations.

| Release | Main changes | Thank you |
| --- | --- | --- |
| [v0.3.0](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.3.0) · final Legacy | [Since Stable v0.2.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.2.1...v0.3.0). Carries the 0.3.0 preview launcher changes forward and restores AMD FSR runtimes. Adds Vulkan memory diagnostics and a one-launch copied-buffer retry. | [Ripthorn] reported [#5] and [#6]. [vmpgninGIT] reported [#1]. [BrutusBossNL] reported [#2], [#3] and [#4]. |
| [v0.2.1](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.2.1) · Stable hotfix | [Since Stable v0.2.0](https://github.com/BrutusBossNL/DekuForge/compare/v0.2.0...v0.2.1). Fix 8.3 and dotted TEMP paths, shorten runtime staging and add cold setup validation. | [BrutusBossNL] reported [#4]. |
| [v0.3.0-preview.3](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.3.0-preview.3) | [Since preview.2](https://github.com/BrutusBossNL/DekuForge/compare/v0.3.0-preview.2...v0.3.0-preview.3). Fix setup paths and add the release list with contextual update actions. | [BrutusBossNL] reported [#4]. |
| [v0.3.0-preview.2](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.3.0-preview.2) | [Since preview.1](https://github.com/BrutusBossNL/DekuForge/compare/v0.3.0-preview.1...v0.3.0-preview.2). Restore the original updater health-report contract. Report update results and prefill failure reports. | No additional linked PR or issue in the delta. |
| [v0.3.0-preview.1](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.3.0-preview.1) | [Since the previous Preview](https://github.com/BrutusBossNL/DekuForge/compare/v0.2.0-preview.2...v0.3.0-preview.1). Add Mods and guarded code rebuilds. Fix scrolling artwork and prepare the complete NVIDIA Frame Generation dependencies. | [vmpgninGIT] reported [#1]. [BrutusBossNL] reported [#2] and [#3]. |
| [v0.2.0](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.2.0) and [v0.2.0-preview.2](https://github.com/BrutusBossNL/DekuForge/releases/tag/v0.2.0-preview.2) | First Early Access Stable and its preceding Preview. Include Windows setup and launcher updates, guided save import, diagnostics and the integrated Cheat Manager. | See the release notes and [third-party notices](THIRD_PARTY_NOTICES.md). |

[sirtheta]: https://github.com/sirtheta
[Exposed77]: https://github.com/Exposed77
[EtaYorius]: https://github.com/EtaYorius
[Ripthorn]: https://github.com/Ripthorn
[vmpgninGIT]: https://github.com/vmpgninGIT
[BrutusBossNL]: https://github.com/BrutusBossNL
[#1]: https://github.com/BrutusBossNL/DekuForge/issues/1
[#2]: https://github.com/BrutusBossNL/DekuForge/issues/2
[#3]: https://github.com/BrutusBossNL/DekuForge/issues/3
[#4]: https://github.com/BrutusBossNL/DekuForge/issues/4
[#5]: https://github.com/BrutusBossNL/DekuForge/issues/5
[#6]: https://github.com/BrutusBossNL/DekuForge/issues/6
[#7]: https://github.com/BrutusBossNL/DekuForge/issues/7
[#8]: https://github.com/BrutusBossNL/DekuForge/issues/8
[#9]: https://github.com/BrutusBossNL/DekuForge/pull/9
[#10]: https://github.com/BrutusBossNL/DekuForge/pull/10
[#11]: https://github.com/BrutusBossNL/DekuForge/pull/11
[#12]: https://github.com/BrutusBossNL/DekuForge/issues/12
[#13]: https://github.com/BrutusBossNL/DekuForge/pull/13
[#14]: https://github.com/BrutusBossNL/DekuForge/issues/14
