# Update Layout Clone to 0.3.6

Submitted as [!726](https://gitlab.com/kicad/addons/metadata/-/merge_requests/726).
Both validation pipelines passed. KiCad merged the update on 3 November 2026.
Version 0.3.6 is available through the official PCM catalogue.

Add the 0.3.6 Windows / KiCad 10.0 IPC testing release of
`com.github.mey-26.kicad-layout-clone`. Preserve all 0.3.5, 0.3.4, 0.3.3 and 0.3.2
version objects unchanged; the 0.3.5 update !694 is already merged.

- Exclude padless logo/text/graphics footprints from the component model, so
  repeated hidden references do not block board loading. Keep duplicate-reference
  protection for pad-bearing components.
- Add explicit opt-in placement-only matching for differently wired groups,
  preserving type/value/footprint/exact-pad-number compatibility and pad nets.
  The default connectivity matching stays enabled. Changing modes requires a
  new preview; placement-only mode does not infer terminal swaps from nets.
- Preserve existing no-connect normalization, bilingual UI, footprint edits and
  transaction checks. No PCB, schematic, library or automatic save operations
  are added.

76 public tests and 153 Windows development tests passed; the optional external
KiCad C++ flip oracle was skipped. A real reset/boot group was previewed read-only
and the user confirmed the local workflow. No new live native Undo/Redo checks
were run. Validate the public ZIP, checksum, size, schema and unchanged version
history before submitting.
