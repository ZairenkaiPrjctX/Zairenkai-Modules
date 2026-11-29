# Project context: Zairenkai-Modules

> Owned by this repository. Update it whenever verified facts change. Label every statement
> **Verified** (with `Evidence:`), **Unverified**, or **Unknown / Not Configured**.

## Identity

| Field | Value | Status |
|---|---|---|
| Repository | `ZairenkaiPrjctX/Zairenkai-Modules` | Verified. Evidence: GitHub API |
| Visibility | public | Verified. Evidence: `list_repos`, 2026-10-22 |
| Default branch | `dev` | Verified. Evidence: `gh repo list`, 2026-10-22 |
| Purpose | Packages the single `zairenkai` root module from the Core, FAS and Tuning builds | Verified. Evidence: maintainer decision 2026-10-22; `module/`, `scripts/assemble.py` |
| Licence | Apache-2.0 (`LICENSE`, `NOTICE`). The zip is an aggregate: it also carries ztune under GPL-3.0-only with its source | Verified. Evidence: repository tree; `assemble.py`; maintainer decision 2026-10-22 (separate GPL component) |

## Contents

| Area | Location | Status |
|---|---|---|
| Module scripts, installer stub, KernelSU/APatch WebUI | `module/` | Verified. Evidence: host shellcheck, POSIX sh integrity checks, Node captured-output tests, Chromium stand-in render, 2026-10-23. **Unverified** on a device |
| Component lock | `components.lock.json` | Verified. Evidence: file at `ac8954ef`: module `0.3.3`; Core `25e308f1`, FAS `3af15a15`, Tuning `1bd9c497`. The central Release assigns the published version (`module-v0.3.5` from this source base) and records the exact build matrix. Device validation remains pending. |
| Assembler | `scripts/assemble.py` | Verified. Evidence: stand-in component tests (including GPL source and `SHA256SUMS`) and real arm64 NDK r27d archives, 2026-10-22/23. |
| CI | `.github/workflows/ci.yml`, `.github/workflows/release.yml` | Verified. Evidence: `dev` at `ac8954ef` has green CI runs; the central Release run 46240046305 passed and published `module-v0.3.5` with the manifest. Module changes still need CI and a central release before publication. |
| Docs | `README.md`, `docs/` | Verified. Evidence: files present. |

## Key facts

- Module id `zairenkai`; data `/data/adb/zairenkai/core` (zcored) and `/data/adb/zairenkai/fas`
  (zfasd). Verified. Evidence: `module/*.sh`; Core `daemon.rs`/`fas.rs` and FAS `daemon.rs`
  defaults at the locked commits.
- The earlier separate modules `zairenkai_core` and `zairenkai_fas` are superseded; the
  installer warns about them and Core reports them. Verified. Evidence: `module/customize.sh`;
  Core `engine.rs` end-to-end test.
- FAS is packaged in the distributed module by the maintainer's decision of 2026-10-22. Its
  hardware validation is still pending (Zairenkai-App `docs/integration/fas-provenance.md`).
- Security (0.3.0): the zip carries `SHA256SUMS`; `customize.sh` aborts on a mismatch or an
  unlisted file, `service.sh` starts nothing when a file changed (`integrity.log`, "Blocked" in the
  manager), uninstall signals only this module's processes and never follows a symlinked data
  directory, and the WebUI has a strict Content-Security-Policy and routes changes through Core.
  `SHA256SUMS` proves integrity, not authenticity (the app's signed catalog does that). Verified. Evidence:
  host tests `tests/test_scripts.py`, `tests/test_webui.py`, `docs/SECURITY.md`,
  2026-10-23. **Unverified** on a device, including whether KernelSU's WebView delivers
  `ksu.exec` results under the page's policy.

- First device evidence (2026-10-23, user screenshot): KernelSU-Next with "Hybrid Mount
  metainstall", arm64, API 37, installing 0.3.0. Steps 1 (device) and 2 (`SHA256SUMS`, busybox
  `sha256sum`) passed; the install then aborted with "The package has no bin/zcored" because
  KernelSU-Next extracts without file modes and `customize.sh` tested `-x` before `set_perm`.
  0.3.1 tests presence instead. Verified. Evidence: reproduced on host with files extracted at
  0644; fixed behavior covered by `tests/test_scripts.py`. **Unverified** on device until reinstalled.

- Releases: `module.prop`'s `updateJson` points at `Zairenkai-Release/releases/latest/download/update.json`.
  The central Release publishes `module-v<version>` with the ZIP and `artifact-manifest.json`;
  `module-v0.3.5` is published and pinned by the App (verified 2026-11-29). This repository's
  workflow builds a candidate artifact only: its former draft job used the wrong repository and
  `v<version>` tag and was removed. Device validation is still pending.

## Tuning path diagnosis (2026-10-27)

The user's KernelSU 3.4.1 screenshot shows module v0.3.1 with Core 0.1.0 reporting
`PermissionRestricted` for `tuning.io_scheduler` and `tuning.gpu_governor`. Core's current `dev`
commit `377ba4508321557f378d0188f05ff5c643ee62b4` contains a correction for Android's
platform-managed `/data` ownership validation. The published v0.3.1 module still pins Core
`345fc7f8c9e192c6a5b7d4e4f923f3b2b3cf33fb`; this patch advances that pin and the module to
0.3.2. Tuning writes are still intentionally denied unless an exact-device hardware-validation
profile authorizes them. A successful build does not substitute for a device retest.

## Authoritative sources

| Topic | Source |
|---|---|
| Repository facts | this file |
| Architecture | `AGENT/ARCHITECTURE.md` |
| Build | `docs/BUILDING.md` |
| Recovery | `docs/RECOVERY.md` |
| Compatibility | `docs/COMPATIBILITY.md` |
| Organization standards | `ZairenkaiPrjctX/.github` → `agent-foundation/standards/` |

## Related repositories

- Zairenkai-Core, Zairenkai-FAS and Zairenkai-Tuning (GPL-3.0): components, pinned in
  `components.lock.json`.
- Zairenkai-App: installs this module through the root manager. Verified. Evidence: App
  `integration/system-modules.json`.

## Open questions

- Which device will run the first install?
- Should the module zip be signed here, or only through the app's signed catalog?
