# Historical compiler and assembler fidelity investigation 001

Status: bounded diagnostic investigation complete. Bulk reconstruction remains
suspended. No compiler profile, verification script, source version, or ledger
entry was modified.

## Toolchain configuration evidence

The active GCC 2.7.2 profile is the local `GNU C 2.7.2 PlayStation target`
artifact, built from the pinned old-gcc source commit
`b74211c9d959e9724802f3177c8229cd67202c87`. Its configured historical lane is
`-O2 -G0`, PSX O32 defaults, GCC-emitted MIPS assembly, MASPSX `aspsx 2.56`
behavior with `--expand-div`, and GNU `mipsel-linux-gnu-as 2.42` with
`-mips1 -G0`. The GCC archive digest is
`500a459b3485e885a8d302cac23c2a4632f3900e03a09153f6190699fd723571`.

The local PSX target patch establishes little endian, R3000/ISA-I defaults,
soft float, GAS-compatible output, PSX calling/stack conventions, and unsigned
plain `char`. The compiler's own assembly header confirms `-mgas -msoft-float`,
R3000/ISA-I, and `-G0`. An explicit `-mabi=32` is rejected by the historical
compiler, so the profile's `psx-o32-default` is the supported ABI mode rather
than an omitted modern flag.

MASPSX is pinned to commit
`423ffc6bca05e53f9b7ab06159d0cbe71111bc90`. Its documented role is to convert
old GCC/ASPSX-style assembly for GNU `as`; it performs pseudo-instruction
handling, load/use and branch-delay NOP insertion, selected `div` expansion,
and version-specific `$at`/`li` behavior. It is not a register allocator or a
source-level optimizer. GNU `as` is the final encoder; the local version is
Binutils 2.42.

## Bounded experiment

The experiment used two existing controls and did not generate source variants:

| control | role | GCC profile |
| --- | --- | --- |
| `main:MAIN:80104ccc` | previously verified raw-exact positive control | GCC 2.7.2 / MASPSX 2.56 |
| `overlay:STAGE01:801dc898` | boundary-qualified one-word nonmatch | GCC 2.7.2 / MASPSX 2.56 |

For each control, the recorded GCC assembly was replayed through MASPSX 2.56,
2.77, and 2.86 and then GNU `as` with the same `-mips1 -G0` assembler flags.
The replay produced six objects. All six completed successfully. All 86
focused MASPSX unit tests covering literal expansion, `$at` expansion, NOP
insertion, and division expansion passed.

Detailed machine-readable evidence is in
`compiler_fidelity_audit.json`; the control manifest is
`controls.json`. The replay outputs are under `replays/`.

## Stage findings

### Positive raw-exact control

The recorded candidate is raw-exact against the target with zero relocations.
GCC assembly, MASPSX assembly, and final object disassembly each contain 13
instructions. MASPSX made no semantic sequence change on this source shape;
GNU `as` only changes textual aliases/presentation. Replaying the same GCC
assembly through MASPSX 2.56, 2.77, and 2.86 produced the same object SHA-256
`5191b60b05005fe4b135a810790c83afcb73a7f2006df1744521c6e52ac41005` as the
recorded object. The raw target comparison remains exact because the target
`.text` bytes, not the full ELF-file hash, are the strict comparison unit.

### Boundary-qualified near nonmatch

The recorded target has 27 instructions and one resolved `R_MIPS_26` call
relocation. The candidate's GCC assembly has 22 explicit instructions because
the old compiler emits the hazard-sensitive sequence without the inserted
NOPs. MASPSX expands this to 27 instructions by inserting five load/use or
branch-delay NOPs and normalizing selected `move` forms. GNU `as` produces the
same function sequence plus one trailing section/alignment NOP outside the
qualified function body; the boundary audit keeps that padding separate.

The only raw mismatch inside the qualified function is at byte offset 60:

```text
target:    ori v0,zero,0x0e       0x3402000e
candidate: li  v0,0x0e            0x2402000e
```

The call relocation resolves correctly and is not the mismatch. Replaying the
same GCC assembly through MASPSX 2.56, 2.77, and 2.86 produced the identical
candidate object SHA-256
`17ae1d79a61f5183a303c84a990efe23920194ce047d4a1be0201b9749e15e7c` each
time. Therefore neither MASPSX release selection nor GNU `as` caused this
word difference. The compiler assembly already contains `li`; MASPSX preserves
that source-level pseudo, and GNU `as` encodes it as `addiu`.

## Ranked hypotheses

1. **GCC instruction selection / source expression (high confidence).**
   Literal materialization, register allocation, evaluation order, prologue
   shape, and call scheduling are fixed before MASPSX. The near-match's only
   raw difference is already visible at the compiler assembly stage.
2. **MASPSX hazard and delay-slot transformation (confirmed mechanism, not
   the near-match defect).** MASPSX is responsible for the five NOPs needed to
   turn GCC's compact assembly into the final instruction stream. This explains
   recurring instruction-count changes between compiler `.s` and object
   disassembly, but the control shows that the transformation is correct for
   this shape.
3. **Assembler pseudo expansion (low confidence for recurring semantic
   mismatches).** GNU `as` expands `li` and aliases, but the three-version
   replay is byte-identical. It can explain the encoding of a compiler-emitted
   `li`, not why the compiler emitted `li` rather than the target's `ori`.
4. **ABI/profile flags (low confidence on this evidence).** The target patch and
   emitted headers consistently establish PSX defaults. Existing configuration
   matrices found GCC-release effects but no reproducible MASPSX or
   `expand-div` improvement on the calibration samples. No profile change is
   justified.
5. **ELF boundary/padding (confirmed reporting distinction, not a code fix).**
   Trailing alignment NOPs can change section size and decoded object count,
   while qualified `FUNC` size remains the function boundary. The audit already
   separates this from instruction mismatches.

## Conclusions and bounded next step

The current pipeline is faithful for the tested positive control and for the
near-match's relocation, NOP, delay-slot, and final encoding path. Recurring
register allocation, instruction scheduling, call-frame, and literal-selection
differences originate in GCC code generation or the C source model. MASPSX
does introduce required architectural NOPs and pseudo expansions, but the
tested versions are interchangeable for these controls.

No profile or pipeline change is authorized. The next diagnostic, if needed,
should remain bounded to GCC-generated `.s` comparisons for one source shape
at a time, using a positive control and a boundary-qualified nonmatch. It must
not reopen unsigned-literal variants, bulk reconstruction, or speculative
source generation.
