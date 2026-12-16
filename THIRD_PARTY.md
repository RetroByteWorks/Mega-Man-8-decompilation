# Third-party attribution and license boundaries

This integration adapts PSXDecomp 0.7.2 procedures and metadata conventions.
PSXDecomp is MIT-licensed; its upstream repository and pinned source records
remain the authority for copied substantial code. The Mega Man 8 integration
contains fresh, stdlib-only probes and ledgers rather than vendored upstream
runtime code.

Reusable upstream components and licenses:

- [`splat`](https://github.com/ethteck/splat) — MIT; use as the PS-X EXE
  splitter when a local installation is available.
- [`maspsx`](https://github.com/mkst/maspsx) — MIT; PS1 assembler compatibility
  layer, pinned in the compiler profile metadata.
- [`spimdisasm`](https://github.com/Decompollaborate/spimdisasm) — MIT; MIPS
  disassembly reference used by the PSXDecomp ecosystem, not vendored here.
- [`rabbitizer`](https://github.com/Decompollaborate/rabbitizer) — MIT; local
  instruction decoder dependency recorded by the toolchain manifest.
- [`PyYAML`](https://github.com/yaml/pyyaml) — MIT; local Python dependency
  used by the configured tool environment.
- [`old-gcc`](https://github.com/decompals/old-gcc) source candidates — GCC
  GPL-2.0-or-later terms; use only from a lawful local source/build location
  and keep the source license with that installation. The repository records
  release digests and commits but does not redistribute compiler binaries.
- `psyq-obj-parser` — GPL-2.0; not integrated here. It may only be used with a
  developer-supplied SDK outside this repository.

The pinned commits and release digests for local tools are in
`.toolchain/toolchain_manifest.json`. No third-party source, binary, SDK, or
license text is copied into this repository. If a future change vendors code,
its full license notice and attribution must be added here and reviewed before
publication.

Sony PsyQ SDK files, SDK libraries, original executables, and overlays are
proprietary or distribution-sensitive inputs. This project records hashes,
signatures, and metadata only; it does not redistribute those files.
