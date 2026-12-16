# Subsystem object movement 002 correction 001 audit

The completed correction queue contains five sources × four retained
historical profiles = 20 compiled objects. All 20 reached object comparison;
there were zero source compile failures, zero assembler/object-tool failures,
and zero incomplete profile reports. The raw comparison used explicit symbol
resolution only for reported relocations and kept unresolved fields visible.

The exact word-level deltas are in
`subsystem_object_movement_002_correction_001_audit.csv`. GCC 2.7.2 is the
provisional priority profile: the C, D, and E corrections reduce 1/2/1 raw
mismatches to zero and produce `exact_with_resolved_relocations`. A and B
remain one-word mismatches because their local `R_MIPS_26` loop jumps cannot
be resolved from the isolated object alone. The other profiles remain
controls: D improves from seven to six mismatches, while A/B/C/E stay at six.
No function gained or lost instructions: A/B remain 18 instructions and C/D/E
remain 16. The improvements are branch polarity, record stride, and resulting
instruction-word selection, not weakened matching.

The historical aggregator previously looked only at canonical
`matching_status`, so raw-exact `MAIN:801058bc` was reported as
`profile-nonmatching`. It now records canonical and raw profile sets
separately. A raw status is promoted only for `exact`,
`exact_with_relocations`, or `exact_with_resolved_relocations` with zero
unresolved relocations. Thus 801058bc and corrected C/D/E are raw historical
verification candidates; none is promoted to a canonical C match.

Pool-family evidence remains consistent across A-E: byte active flags at +0,
first-inactive selection, shared `v1` base/end register shape, and global
HI16/LO16 relocation pairs. A/B use 0x60 records, C/E use 0x40, and D uses
0x50. GCC 2.8/2.95 control differences are primarily global-address
materialization and register allocation/scheduling (the candidate commonly
materializes the first global in `v0`, while the target uses `v1`), not a
different field layout. Separate translation units are sufficient for the
GCC 2.7.2 C-E raw results; exact original TU ownership remains unproven.

The five sources remain genuine readable C and preserve the existing cleanup
anchor at 801058bc. A/B are deferred with the local-jump blocker; no assembly
fallback was added.
