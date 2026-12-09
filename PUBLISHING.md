# Official KiCad PCM publication

The package identifier is `com.github.mey-26.kicad-layout-clone`.
Version 0.3.6 is a Windows / KiCad 10.0 IPC testing release.

## Catalogue status checked on 9 December 2026

Version 0.3.6 is available in the official [PCM catalogue](https://repository.kicad.org/repository.json), along with versions 0.3.2–0.3.5.
KiCad merged the [0.3.6 metadata update !726](https://gitlab.com/kicad/addons/metadata/-/merge_requests/726) on 3 November 2026.
Both the [merge-request validation](https://gitlab.com/MEY-26/metadata/-/pipelines/3017057925) and the
[fork validation/build](https://gitlab.com/MEY-26/metadata/-/pipelines/3017053039) passed.
The [GitHub release](https://github.com/MEY-26/kicad-layout-clone/releases/tag/v0.3.6) also provides the PCM ZIP for offline installation.

## Build and verify

Run `python build_pcm.py` at the repository root. It produces
`dist/Layout_Clone-0.3.6-pcm.zip`, `dist/SHA256SUMS.txt`, and submission metadata/icon
under `dist/submission/packages/com.github.mey-26.kicad-layout-clone/`.
Archive metadata has exactly one version, omits download fields and declares
`runtime: ipc`. The catalogue submission must retain all four existing versions.

The 0.3.6 package has SHA-256
`6b6c9c64235e0bc7f9f64aec8d743f9728a45f685219e25f5f0a257368091c34`,
a download size of 71,930 bytes and an install size of 206,010 bytes.
Published archives are immutable; use a new version for changes.

## Validation scope

76 public tests passed; one optional independent KiCad C++ flip-oracle test
was skipped because its external fixture was not available. Windows development
checks passed 153 tests with the same optional check skipped. Public fixtures
are synthetic and contain no user PCB or schematic data.

Coverage includes the default strict connectivity checks, explicit placement-only
matching, exact pad-number compatibility, ambiguous parts, no net-derived
terminal swaps in placement-only mode, preview invalidation on mode changes,
English/Turkish UI, preserved pad nets, graphics-only duplicate references and
the existing no-connect pad normalization. A real reset/boot group was previewed
read-only, and the user confirmed the local placement workflow works.
New live native Undo/Redo checks were not run. Linux/macOS runtime is unverified.
