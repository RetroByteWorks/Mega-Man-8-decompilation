# Compiler calibration 001

This ten-function manifest is a configuration experiment, not a reconstruction
or correction batch. It uses confidently understood sources and deliberately
covers both resident and overlay code:

| function | module | calibration role |
| --- | --- | --- |
| `MAIN:8010179c` | resident | two-instruction leaf |
| `STAGE05:801e7a58` | overlay | leaf with byte store in return delay slot |
| `MAIN:80104c04` | resident | absolute global array access and loop/index lowering |
| `STAGE0D:801f4dd4` | overlay | absolute global byte store and signed halfword input |
| `STAGE05:801dfb9c` | overlay | linked-object pointer and paired field copies |
| `MAIN:80104d18` | resident | typed motion/physics structure update |
| `STAGE04:801dd714` | overlay | branch and object-field clamp |
| `STAGE04:801dadb4` | overlay | branch with paired stores |
| `STAGE05:801d939c` | overlay | external call, stack frame, and call delay slot |
| `MAIN:800fd100` | resident | typed wrapper and call/ABI behavior |

Six are preserved exact calibration sources; the four global/call cases are
confidently understood but remain useful negative controls for configuration
and source-model differences. The manifest preserves source paths and
provenance for every row.
