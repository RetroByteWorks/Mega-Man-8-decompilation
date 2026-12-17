# F0522 assembly-guided correction analysis

The two F0522 siblings are `overlay:STAGE07:801dc198` and
`overlay:STAGE0D:801f2150`. Their target assembly independently shows:

- a signed `lh` from overlapping global `_DAT_801d292a`, not a 32-bit `lw`;
- a signed `slt`, not `sltu`;
- a 0x20-byte frame;
- preservation of the original threshold for the branch delay-slot store.

The generated baseline declared `DAT_801d292a` as `u32`, yielding `lw/sltu`
and a 0x18-byte frame. Correction 001 changed the declaration to `short` and
recovered the signed load/compare. Corrections 002 and 003 tested readable C
forms that preserve a local threshold before and after the helper calls.
Correction 004 tested a typed object-pointer signature and helper prototype.

All four variants passed C89 and modern compilation. Historical correction 002
and correction 003 compiled in all four profiles, but neither matched; their
strict audits had zero SHA failures and no promoted identities. Correction
004 is instructionally identical to correction 001 under the modern compiler,
so it is retained as a documented deferred hypothesis rather than queued as a
duplicate historical attempt.

Reusable evidence: overlapping `_DAT_` symbols must be typed from target
loads and comparison signedness before applying the generic EASY generator.
Remaining differences are the target's frame size, register allocation, and
delay-slot scheduling; these require deeper compiler/backend or original-type
research and are not resolved by another equivalent readable-C spelling.
