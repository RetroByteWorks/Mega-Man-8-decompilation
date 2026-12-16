# Batch 002 historical investigation

The completed incremental run contains 25/25 compile-ready functions for all
four profiles, zero profile failures, six canonical historical matches, and a
measured wall time of 24.448068 seconds. This is the verification baseline:
25 functions per run, or 1.022576 functions/second across the four-profile
queue. The per-profile wall times range from 5.629421 to 6.604981 seconds.

## Raw audit

The six historically verified functions were audited against the external raw
manifest using the produced historical objects. All 24 profile/function
comparisons were raw exact. The audit is metadata-only and does not copy target
bytes; results are in `historical_raw_audit.csv` and
`historical_raw_audit.json`.

The repository's modern status contains ten raw-exact functions. Its actual
intersection with the six historical matches is three F0367 members. Therefore
the evidence contains seven, not four, modern raw-exact functions that are not
canonical historical matches. Three other functions (F0380) are historically
exact even though their modern GCC output is not raw exact. This discrepancy is
recorded rather than silently changing the counts.

### Modern raw-exact but not historically canonical

- `F0364`: `801dad00`, `801d8d64`, and `801dc05c`.
- `801dfd08`, `801e6374`, and `801e6358`.
- `801e7a4c`.

The first six produce the target words in the historical object over the target
function length, but the old compiler/assembler listing contains a trailing
`nop` after the return sequence. The canonical lane sees that extra listing
token; the raw lane correctly reports exact bytes for the target-sized object.
These are representation/symbol-boundary mismatches, not C semantic failures.

`801e7a4c` is the genuine byte mismatch. The target uses signed `lb`, while
the historical compiler emitted unsigned `lbu` from the original `char *`
declaration. Its modern C output already matched the target. The source was
corrected to `signed char *`, recompiled, and remains modern canonical/raw exact.
Only this modified source is queued in
`historical_verification_queue_batch_002_correction_001.csv` for a future
incremental historical check.

### Historical matches outside the modern raw-exact set

The three F0380 members (`801dd714`, `801da648`, `801da174`) are canonical and
raw exact under every historical profile, despite modern GCC choosing the
opposite register/condition layout. This is useful engine knowledge: the
historical allocator and scheduler reproduce the target branch shape from the
same high-level family semantics, so the modern mismatch should remain
deferred rather than being “corrected” by distorting the C.

The three F0367 members remain canonical/raw/historical exact after the branch
alias and local-label normalization. Existing exact matches are preserved.
