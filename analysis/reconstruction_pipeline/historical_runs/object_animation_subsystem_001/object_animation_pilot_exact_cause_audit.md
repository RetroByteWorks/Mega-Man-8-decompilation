# Object-animation pilot exact-cause audit 001

The audit covers 20 historical objects across 5 functions. It found 0 exact functions, 15 boundary-failing objects, zero SHA-256 failures, and zero relocation failures.

A boundary failure means the ELF FUNC symbol size is not exactly the independently counted target instruction span. Raw bytes remain strict and are not truncated for comparison.

## main:MAIN:801048dc

- Target span: 33 instructions (132 bytes).
- ELF FUNC sizes: `{"gcc-2.7.2-psx-o2-g0": 144, "gcc-2.8.0-psx-o2-g0": 132, "gcc-2.8.1-psx-o2-g0": 132, "gcc-2.95.2-psx-o2-g0": 136}`.
- Size deltas: `{"gcc-2.7.2-psx-o2-g0": 12, "gcc-2.8.0-psx-o2-g0": 0, "gcc-2.8.1-psx-o2-g0": 0, "gcc-2.95.2-psx-o2-g0": 4}`.
- Boundary-qualified profiles: gcc-2.8.0-psx-o2-g0;gcc-2.8.1-psx-o2-g0.
- Boundary failures: gcc-2.7.2-psx-o2-g0;gcc-2.95.2-psx-o2-g0.
- Raw mismatch counts: `{"gcc-2.7.2-psx-o2-g0": 25, "gcc-2.8.0-psx-o2-g0": 27, "gcc-2.8.1-psx-o2-g0": 27, "gcc-2.95.2-psx-o2-g0": 33}`.
- Cause: GCC 2.7.2 emits a 36-instruction body with an 8-byte stack frame and GCC 2.95.2 emits a 34-instruction body for a 33-instruction target; GCC 2.8.x has target-sized FUNC metadata but still differs in loop register allocation and scheduling.

## main:MAIN:80104a40

- Target span: 10 instructions (40 bytes).
- ELF FUNC sizes: `{"gcc-2.7.2-psx-o2-g0": 40, "gcc-2.8.0-psx-o2-g0": 40, "gcc-2.8.1-psx-o2-g0": 40, "gcc-2.95.2-psx-o2-g0": 44}`.
- Size deltas: `{"gcc-2.7.2-psx-o2-g0": 0, "gcc-2.8.0-psx-o2-g0": 0, "gcc-2.8.1-psx-o2-g0": 0, "gcc-2.95.2-psx-o2-g0": 4}`.
- Boundary-qualified profiles: gcc-2.7.2-psx-o2-g0;gcc-2.8.0-psx-o2-g0;gcc-2.8.1-psx-o2-g0.
- Boundary failures: gcc-2.95.2-psx-o2-g0.
- Raw mismatch counts: `{"gcc-2.7.2-psx-o2-g0": 5, "gcc-2.8.0-psx-o2-g0": 5, "gcc-2.8.1-psx-o2-g0": 5, "gcc-2.95.2-psx-o2-g0": 10}`.
- Cause: The 10-instruction boundary is qualified in three profiles, but every profile differs in boolean-result materialization and register use; the 2.95.2 object also carries an 8-byte FUNC overrun.

## main:MAIN:80105c60

- Target span: 29 instructions (116 bytes).
- ELF FUNC sizes: `{"gcc-2.7.2-psx-o2-g0": 112, "gcc-2.8.0-psx-o2-g0": 112, "gcc-2.8.1-psx-o2-g0": 112, "gcc-2.95.2-psx-o2-g0": 112}`.
- Size deltas: `{"gcc-2.7.2-psx-o2-g0": -4, "gcc-2.8.0-psx-o2-g0": -4, "gcc-2.8.1-psx-o2-g0": -4, "gcc-2.95.2-psx-o2-g0": -4}`.
- Boundary-qualified profiles: none.
- Boundary failures: gcc-2.7.2-psx-o2-g0;gcc-2.8.0-psx-o2-g0;gcc-2.8.1-psx-o2-g0;gcc-2.95.2-psx-o2-g0.
- Raw mismatch counts: `{"gcc-2.7.2-psx-o2-g0": 26, "gcc-2.8.0-psx-o2-g0": 29, "gcc-2.8.1-psx-o2-g0": 29, "gcc-2.95.2-psx-o2-g0": 29}`.
- Cause: All profiles report a 28-instruction/112-byte FUNC for a 29-instruction/116-byte target. The short ELF FUNC boundary is accompanied by different pool-scan register setup and global-address scheduling.

## main:MAIN:80105d48

- Target span: 29 instructions (116 bytes).
- ELF FUNC sizes: `{"gcc-2.7.2-psx-o2-g0": 112, "gcc-2.8.0-psx-o2-g0": 112, "gcc-2.8.1-psx-o2-g0": 112, "gcc-2.95.2-psx-o2-g0": 112}`.
- Size deltas: `{"gcc-2.7.2-psx-o2-g0": -4, "gcc-2.8.0-psx-o2-g0": -4, "gcc-2.8.1-psx-o2-g0": -4, "gcc-2.95.2-psx-o2-g0": -4}`.
- Boundary-qualified profiles: none.
- Boundary failures: gcc-2.7.2-psx-o2-g0;gcc-2.8.0-psx-o2-g0;gcc-2.8.1-psx-o2-g0;gcc-2.95.2-psx-o2-g0.
- Raw mismatch counts: `{"gcc-2.7.2-psx-o2-g0": 26, "gcc-2.8.0-psx-o2-g0": 29, "gcc-2.8.1-psx-o2-g0": 29, "gcc-2.95.2-psx-o2-g0": 29}`.
- Cause: All profiles report a 28-instruction/112-byte FUNC for a 29-instruction/116-byte target. The short ELF FUNC boundary is accompanied by different pool-scan register setup and global-address scheduling.

## main:MAIN:80105dbc

- Target span: 29 instructions (116 bytes).
- ELF FUNC sizes: `{"gcc-2.7.2-psx-o2-g0": 112, "gcc-2.8.0-psx-o2-g0": 112, "gcc-2.8.1-psx-o2-g0": 112, "gcc-2.95.2-psx-o2-g0": 112}`.
- Size deltas: `{"gcc-2.7.2-psx-o2-g0": -4, "gcc-2.8.0-psx-o2-g0": -4, "gcc-2.8.1-psx-o2-g0": -4, "gcc-2.95.2-psx-o2-g0": -4}`.
- Boundary-qualified profiles: none.
- Boundary failures: gcc-2.7.2-psx-o2-g0;gcc-2.8.0-psx-o2-g0;gcc-2.8.1-psx-o2-g0;gcc-2.95.2-psx-o2-g0.
- Raw mismatch counts: `{"gcc-2.7.2-psx-o2-g0": 26, "gcc-2.8.0-psx-o2-g0": 29, "gcc-2.8.1-psx-o2-g0": 29, "gcc-2.95.2-psx-o2-g0": 29}`.
- Cause: All profiles report a 28-instruction/112-byte FUNC for a 29-instruction/116-byte target. The short ELF FUNC boundary is accompanied by different pool-scan register setup and global-address scheduling.
