# Targeted DuckStation player-object ownership procedure

Purpose: confirm the static player-object candidate and recover the indirect pool-B type-2 handler without changing the ROM, Ghidra projects, or exports.

Use a copy of any savestate DuckStation writes. Addresses below are MIPS virtual addresses used by the analysis; if the debugger presents physical addresses, subtract `0x80000000` from KSEG0 addresses.

## Breakpoint sequence

### 1. Confirm input publication

Break at `0x801019d0`. At entry and return record the caller PC, raw `0x801b2954`, masks `0x801b28ec..0x801b28f8`, current `0x8015e294`, previous `0x8015e296`, and edge `0x8015e298`. Expected: one publication per gameplay input update. Record the caller as the missing scheduler evidence.

### 2. Capture player construction

Break at `STAGE00:0x801df5b8`, resident allocator `0x80105628`, the instruction after its call (`0x801df5e4`), the stage-owner store `0x801df6a4`, and global store `0x801df6ac`.

At allocator return, record `v0` and calculate `(v0 - 0x801b12ac) / 0x60`. Expected: a pool-B slot, the same pointer in source `+0x3c` and `0x801b2980`, with `+0=1`, `+6=2`, and `+7=0`.

### 3. Recover type-2 dispatch

At the STAGE00 pool-B loop in `0x801d81b4`, break on the indirect call at `0x801d8250` (or its equivalent in the loaded overlay). Record the slot pointer in `a0`, `a0+0x06/+0x07`, the loaded function pointer immediately before `jalr`, and the return address. The loaded pointer is the definitive type-2 handler; compare it to `0x80116574` rather than assuming equality. Repeat after a stage transition.

### 4. Correlate input and candidate fields

Set an execution breakpoint on the recovered type-2 handler and watch the candidate slot's `+0x0c..+0x20`, `+0x25`, `+0x27`, `+0x2e`, `+0x31/+0x32`, `+0x54`, and `+0x5c`. Press one control at a time and log normalized current/edge words before field changes. A causal button-to-field sequence is ownership evidence; same-frame updates alone are not.

Known current-input reads are `0x80116574` bit `0x1000`, STAGE03 `0x801e4dac` mask `0xa000`, STAGE03 `0x801e69a4/0x801e737c/0x801e7a0c` mask `0x90`, and shared service `0x801119e0`. Do not assign button meanings before correlating the mask table and runtime controls.

### 5. Confirm enemy targeting and hit states

Break at `0x80110bec`, `0x80110c78`, `0x801076cc`, `0x8010757c`, and `0x80125a0c`. At the first two, record `0x801b2980`, attacker `a0`, overlap result, and candidate `+0x54`; expected writes are `1/2/3` or `6`. At `0x8010757c`, record source `a0`, every pool-B slot considered, its `+0x06/+0x07`, and the return slot.

### 6. Confirm camera ownership

Watch writes to `0x8015e248`, `0x8015e24c`, `0x8015e24a`, and `0x8015e24e`. Break at STAGE03 `0x801e415c`, STAGE03 `0x801e3d1c`, and STAGE00 `0x801dc7e4`. For `0x801e415c`, compare the stage object's `+0x54` pointer with `0x801b2980`. Record source object and `+0x0e/+0x12` for each camera write. Ordinary player-follow requires a pointer/coordinate match; otherwise classify it as stage/cutscene ownership.

### 7. Observe cleanup and respawn

Watch `0x801b2980`, `0x801b2949`, candidate `+0x00`, and candidate `+0x54`. Break at `0x80116574`, `0x801160c8`, `0x80105864`, resident targets `0x80111b28/0x80111858/0x80111cb4`, and `0x801df5b8`. Expected hypothesis: enemy overlap writes `+0x54=6`; the handler clears/frees the candidate and global pointer; a later stage/checkpoint path constructs a replacement. If not, record the existing-slot reinitialization routine.

## Interpretation

| observation | classification |
| --- | --- |
| type-2 pool-B slot from `0x801df5b8` is written to `0x801b2980` and receives enemy hit-state writes | verified ownership |
| recovered type-2 handler equals `0x80116574` | verified handler association |
| candidate coordinates source ordinary camera writes | high-confidence camera ownership |
| target-selector result equals candidate | high-confidence targeting relationship |
| input change precedes candidate field update | verified input ownership for that state |
| candidate clears but no replacement is constructed | checkpoint/respawn unresolved |

Do not convert an observation into a definitive function name until it is reproduced across two gameplay situations or confirmed by both pointer and dispatch evidence.
