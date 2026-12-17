# Object management and animation subsystem investigation 001

The field-access scan covers 2572 related inventory functions and 2499 functions with parseable object-relative memory accesses. It catalogs 41 offsets: 19 confirmed, 16 inferred, and 6 unknown.

## Confirmed pool contracts

- Pool A: `DAT_8015b174`, 0x1800 bytes, 0x60 stride, 64 records; first inactive selection and +0x48 selected-record clear.
- Pool B: `DAT_801b12ac`, 0xc00 bytes, 0x60 stride, 32 records; first inactive selection and +0x38 allocator/cleanup word.
- Pool C: `DAT_801d184c`, 0x1000 bytes, 0x40 stride, 64 records; first inactive selection.
- Pool D: `DAT_801b1eec`, 0xa00 bytes, 0x50 stride, 32 records; first inactive selection.
- Pool E: `DAT_801cf848`, 0x2000 bytes, 0x40 stride, 128 records; first inactive selection.

All five use a byte active flag at offset zero. The pool-specific tails must not be collapsed into one universal structure merely because C/E share a stride.

## Animation and dispatch evidence

`DAT_8014ff74` is a two-level animation pointer table. A selected entry points to a four-byte record containing a signed halfword frame/command marker, a duration byte, and a second phase/subtimer byte. Object offsets 0x27, 0x28, 0x2e, 0x30, 0x31, and 0x32 form the reusable animation state surface; only the exact semantics of 0x32 remain unresolved. Pool-B and pool-E dispatch tables are independently identified at `0x8015222c` and `0x8015029c`, indexed through object type at +0x06. Overlay state tables remain module-specific until each table pointer is independently identified.

257 previously attempted nonmatching related functions have accesses covered by this catalog. This is a prioritization count, not a claim that any will match after a type change.

The five-function pilot is kept separate and uses existing readable sources for animation offset/completion and pool A/B/D query families; its manifest records the evidence basis and does not alter the verified ledger.
