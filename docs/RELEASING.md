# Releasing the zairenkai module

## What a release is

A GitHub release `module-v<version>` of `ZairenkaiPrjctX/Zairenkai-Release` with these files:

| Asset | Used by |
|---|---|
| `zairenkai-v<version>.zip` | root managers (update) and people installing by hand |
| `zairenkai-v<version>.zip.sha256` | anyone checking the download |
| `update.json` | Magisk, KernelSU and APatch: `module.prop`'s `updateJson` points at `releases/latest/download/update.json`, so the managers offer the newest **published, non-pre-release** version |
| `changelog.md` | the managers' "changelog" link; the release notes |
| `artifact-manifest.json` | the App's artifact pin: source commit, component commits, version/code and ZIP digest |

The Zairenkai app reads the same release list and tells the user when a newer module is out. It
still installs only the module packaged in its own signed APK (Zairenkai-App
`docs/integration/system-module.md`): a release here reaches the app's installer through an app
update, and reaches root managers directly through `updateJson`.

The release workflow in **this** repository (`Module release candidate`) only builds and verifies
the candidate and uploads it as an Actions artifact. It does **not** create a GitHub release: a
draft in `Zairenkai-Modules` would have the wrong tag (`v<version>`) and repository, while the ZIP
already points at `module-v<version>` in `Zairenkai-Release`. Creating one would offer root
managers URLs that cannot exist.

## Steps (maintainer)

1. Keep `module.version` in `components.lock.json` (MAJOR.MINOR.PATCH; the versionCode is
   MAJOR·10000 + MINOR·100 + PATCH) and the matching `CHANGELOG.md` entry up to date. Merge module
   changes into `dev` through review.
2. The central `Zairenkai-Release` `unified-release` workflow resolves the immutable source matrix,
   selects the next monotonic App/Module version, builds every component, assembles the module,
   verifies the full integration and signs the App. Its **publish** job creates the
   `module-v<version>` release with the ZIP, `.sha256`, `update.json`, `changelog.md` and both
   manifests. Check the run summary, changelog, ZIP digest and build manifest before accepting it.
3. The App's artifact sync then pins that published release through a PR and full-integration CI.
   Root managers see the update as soon as the central release is published.

## Trust

`updateJson` makes the central `Zairenkai-Release` repository the source of updates for people who install through a
root manager: whoever can publish a release there can ship a module that runs as root. Keep
release publishing restricted to maintainers, and branch protection on `dev`. Inside the zip,
`SHA256SUMS` protects integrity on the device (`docs/SECURITY.md`); the app's installer
additionally requires its catalog signed by a trusted key.

**Current state (2026-11-29):** `module-v0.3.5` is published from the reviewed source matrix;
the App pins that exact artifact. Device validation remains separate and is not implied by a
green build.
