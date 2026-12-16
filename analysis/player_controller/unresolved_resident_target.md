# Remaining unresolved resident-code target

Target: `0x8010995c`

## Static evidence

- One production reference exists: `STAGE0A` caller `0x801dde8c`, call site `0x801ddea4`.
- The caller loads `s1 = *(a0 + 0x4c)`, calls `0x8010995c`, then if the source object is inactive calls `0x801df50c` and writes `0x0f/0xff` to offsets `+0x52/+0x53` of the referenced record.
- The target is absent from the resident function inventory. It is exactly the first address after the exported body at `0x801098e8`, whose final instruction is at `0x80109958`.
- The next exported resident function begins at `0x80109d5c`, leaving an inventory gap from `0x8010995c` through `0x80109d58`.
- The preceding function `0x801098e8` computes an indexed lookup through a table near `0x801395f0` and returns a scaled value. The target is not part of that exported function according to the saved Ghidra function boundary, but the gap means the original code/data boundary needs verification.

## Assessment

This is a high-confidence missing resident code entry, not evidence that `0x8010995c` is data. A production overlay makes a direct unconditional call to it and the call is represented in the overlay C/assembly exports. Its semantic role is not established: the caller's post-call behavior suggests a stage-object update/helper, but the target's arguments and body are unavailable in the current resident export inventory.

Do not name it or fold it into `0x801098e8` without checking the original main program bytes and Ghidra listing. It is the only `unresolved_resident_code_target` among the 381 unresolved direct calls; the other 380 point to repeated resident targets.

