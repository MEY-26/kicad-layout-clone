# Official KiCad PCM publication

The package identifier is `com.github.mey-26.kicad-layout-clone`.
Version 0.3.6 is a Windows / KiCad 10.0 IPC testing release.

## Catalogue status checked on 2 November 2026

Version 0.3.5 is published in the official [PCM catalogue](https://repository.kicad.org/repository.json).
The [0.3.5 metadata update !694](https://gitlab.com/kicad/addons/metadata/-/merge_requests/694)
was merged on 26 October 2026. Upstream metadata and the generated catalogue
contain 0.3.5, 0.3.4, 0.3.3 and 0.3.2.

The [0.3.6 release](https://github.com/MEY-26/kicad-layout-clone/releases/tag/v0.3.6)
adds explicit placement-only matching for differently wired groups and excludes
padless graphic footprints from the component model.

The new [0.3.6 metadata update !726](https://gitlab.com/kicad/addons/metadata/-/merge_requests/726)
was submitted on 2 November 2026, separately from the merged 0.3.5 request.
The [merge-request validation](https://gitlab.com/MEY-26/metadata/-/pipelines/3017057925)
and [fork validation/build](https://gitlab.com/MEY-26/metadata/-/pipelines/3017053039)
passed for commit `d21db9b80350eb83829e26d177f7f892c0e72d2f`.
The request is open, mergeable and has no conflicts; its only changed file is
this package's metadata, and all four existing version objects are preserved.
Maintainer review and catalogue refresh are still required. Until accepted,
install the 0.3.6 ZIP using **Install from File**.
Published 0.3.5 and older release archives are unchanged.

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
