# Contributing

Mega Man 8 is a copyrighted commercial game. Contributions to this repository
must remain limited to original code, original documentation, metadata, and
lawfully shareable research. Do not upload game media or material copied from
the original disc or proprietary SDKs.

## Keep private inputs private

- Supply `SLUS_004.53`, overlay files, Ghidra projects, SDK files, and local
  toolchains from your own lawful local sources.
- Keep those inputs outside the repository. Use absolute paths only in ignored
  local manifests; committed examples must use placeholders or relative paths.
- Do not commit ROMs, BIN/ISO files, extracted graphics, textures, audio,
  screenshots, proprietary SDK headers/libraries, compiler binaries, Ghidra
  databases, objects, logs, or generated build directories.
- Never attach original game files to an issue or pull request. Share hashes,
  addresses, metadata, or a reproducible description instead.

## Development expectations

- Read `AGENTS.md` before changing reconstruction or verification work.
- Preserve `(module, virtual address)` identities for overlays and keep modern,
  canonical, raw-byte, and historical statuses separate.
- Use hand-authored, assembly-guided sources under
  `reconstruction/manual_candidates/` for new reconstruction work. Do not start
  a bulk candidate campaign during the current accuracy hold.
- Run the smallest relevant compatibility, modern, and historical checks. Keep
  queue-specific results and correction reports isolated, and never overwrite
  completed evidence.
- Mark assumptions, source provenance, blockers, and relocation decisions in
  the relevant manifest or report.

## Pull request checklist

Before opening a pull request:

- Run `git status --short` and inspect `git diff --stat` and the complete file
  list.
- Confirm that no ignored or external input was copied into the tree.
- Search new text for personal absolute paths, credentials, and proprietary
  filenames.
- Run the relevant repository checks and report any unavailable external
  compiler, assembler, game input, or emulator in the pull request.
- Explain whether a result is canonical, raw-byte, historically verified, or
  only a readable C candidate. Do not promote one status from another.

## Contributions and licensing

Contributors retain copyright in original contributions. Unless a contributor
states another compatible license in the contribution, the project recommends
MIT for original source code and tools, and CC BY 4.0 for original prose,
research notes, and metadata. This recommendation does not grant rights to
Capcom's intellectual property or to third-party tools and SDKs.

If a contribution includes third-party material, include its source, license,
and required attribution before submission. Do not assume that a permissive
license for a disassembler, compiler, or SDK permits redistribution of the
game data processed by that tool.
