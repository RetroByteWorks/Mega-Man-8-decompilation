# Iterative pilot-002 correction patterns

## Evidence-backed pattern

Pilot 001 independently produced four strict GCC 2.7.2 raw matches from one
source-level correction: direct indexing of a `PTR_FUN_...` or `PTR_LAB_...`
table. The original Ghidra-shaped expression casts the table address to a
function pointer before indexing, which makes the compiler scale the index by
the wrong element size. Direct table indexing emits the target word-scale
address calculation while preserving readable C and the verified call order.

This pattern is propagated only to candidates with one indirect table dispatch,
1–3 differing GCC 2.7.2 words, matching function boundaries, and no ledger
identity collision.

## Deferred patterns

Pilot-001 did not validate unsigned-state, constant-materialization, or
early-return corrections as matching patterns. Those variants remain deferred;
they are not propagated into pilot 002. Candidates with multiple table
dispatches, larger instruction differences, structure-layout uncertainty, or
signature/ABI differences remain outside the bounded queue.

## Queue

Pilot 002 contains 18 new subsystem-007 siblings. Its manifest, source variants,
family propagation metadata, modern report, and compatibility report are kept
separate from completed subsystem and pilot-001 reports.

