# compiler_experiments_001 code-generation audit

## Imported result

The external run contains five functions and 20 successful compilation
attempts. It took 6.89379 seconds (0.725290 functions/s), produced two
historically verified functions, and had zero profile, compile, and object
failures. The two verified functions match under GCC 2.7.2, 2.8.0, and 2.8.1;
GCC 2.95.2 matches neither.

## Raw-byte verification

All 20 object files were compared twice from the same object paths and
instruction counts:

| comparison | exact | nonmatching | status changes |
| --- | ---: | ---: | ---: |
| relocation fields masked, no symbol resolution | 6 | 14 | — |
| address-suffixed symbols resolved | 6 | 14 | 0 |

Twelve rows contain relocations; four rows contain relocations resolved by the
symbol-address resolver. Symbol resolution reduced the mismatch count in four
`STAGE05:801d939c` rows from 8 to 7, but did not make any function exact. No
unresolved relocations remained after suffix resolution. The resolved lane
therefore strengthened the address comparison without weakening instruction
matching. Reports:

- `historical_runs/compiler_experiments_001/raw_resolution_comparison.csv`
- `historical_runs/compiler_experiments_001/raw_resolution_comparison.json`
- `historical_runs/compiler_experiments_001/historical_raw_audit.json`

## Why GCC 2.95.2 fails the two calibrators

### `overlay:STAGE05:801dfb9c`

GCC 2.7.2/2.8.0/2.8.1 reproduce the target's linked-object copy sequence:

```text
lw v1,0x4c(a0); ...; lw v0,0xc(v1); sw v0,0xc(a0);
lw v0,0x10(v1); sw v0,0x10(a0); jr ra; nop
```

GCC 2.95.2 changes only the second copy's temporary register:

```text
lw v1,0x10(v1); sw v1,0x10(a0)
```

The operation order, field offsets, branch, delay slots, and raw relocation
behavior remain equivalent. This is a register-allocation difference, not a
wrong pointer or structure declaration.

### `main:MAIN:80104ccc`

The older three profiles reproduce the target's 13-instruction movement/
physics schedule: load `+0x18`, subtract `+0x20`, store it, then load `+0xc`,
`+0x10`, and the updated `+0x18`, with the final store in the return delay
slot. GCC 2.95.2 instead loads several values earlier, assigns them to `a1`,
`a2`, and `v1`, stores `+0x18` and `+0x10` before the final addition, and puts
the `+0xc` store in the return delay slot. It is a complete schedule and
register-lifetime change, not a relocation or boundary issue.

The 2.95.2 result is therefore useful negative compiler evidence: the source
model is good enough for three older back ends, but a release-specific backend
change prevents a universal historical match.

## Deferred-family applicability

The successful pattern is strongest for straight-line object copies and
arithmetic updates with explicit field widths and no hidden calls. It supports
testing the deferred F0489, F0646, F0490, F0310, and F0381 families, which
share short object-field sequences and repeated offsets. It is weaker for
F0537 (branch/delay-slot merge), F0102/F0584 (large control-flow shape), and
functions whose prototypes or globals remain unresolved. The targeted 25-row
queue reflects this distinction rather than promoting all deferred functions.

## Controlled optimization evidence

The existing calibration matrix tested the same pilot under `-O1`, `-O2`,
`-O3`, `-G8`, expanded division, and the alternate aspsx 2.77 lane. Each
nonblocked variant remained at 5/10 canonical matches and 10/10 raw matches.
The `-mabi=32` variant was blocked and is not compiler evidence. These results
do not justify changing the pinned historical profile from `-O2 -G0`; they do
justify treating register allocation and scheduling as release-specific
variables. The newly imported five-function set is the smaller calibration
sample for the next controlled experiments.
