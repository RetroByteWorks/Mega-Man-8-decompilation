# UNVERIFIABLE audit 001

Date: 2026-12-17

This is an audit of the 196 identities initially classified as `UNVERIFIABLE`.
It rechecked existing historical objects against the external target through
`tools/psx_raw.py`; it did not copy target bytes or compile new sources. The
resolver recheck and independent ledger reconciliation are recorded below.

## Result

At the initial audit checkpoint the inventory had 4,360 eligible game functions:
370 verified, 564 EASY, 3,600 NEEDS_RESEARCH, and 196 UNVERIFIABLE. After the
independent recheck, the ledger and dynamic inventory contain 413 verified, 607
EASY, 3,600 NEEDS_RESEARCH, and 153 UNVERIFIABLE. The seven pilot-004 sources
remain pending and unchanged.

There were 980 historical status observations. After collapsing repeated empty
object references, 972 historical artifacts were auditable. The current
address-suffix resolver and strict raw comparison separate them as follows:

| Evidence disposition | Unique identities | Audited artifacts | Meaning |
| --- | ---: | ---: | --- |
| Resolver-recovered candidate | 43 | 51 raw-exact artifacts | At least one existing object is raw-exact after explicit address resolution and has an ELF `FUNC` boundary equal to the target boundary. |
| Boundary-evidence gap | 123 | 548 boundary-gap artifacts | The ELF `FUNC` size does not equal the target instruction bytes in at least one artifact; no match is promoted. |
| Genuine instruction nonmatch | 25 | 345 artifacts | After address resolution and a qualified boundary, non-relocation words still differ. |
| Missing symbol evidence | 3 | 20 artifacts | The only remaining unresolved symbols are `ChangeTh`, `CdControlB`, and `SsSeqPause`. |
| Tooling limitation | 2 | 8 artifacts | Historical compile/object artifacts are unavailable or blocked; this is not source mismatch evidence. |

Potential unlocks are bounded by evidence, not promises:

| Improvement | Candidates potentially affected | Demonstrated result |
| --- | ---: | --- |
| `func_0x...`/`FUN_0x...` address-suffix resolution | 43 identities | 51 existing artifacts become raw-exact with qualified boundaries; queued for fresh historical confirmation |
| ELF `FUNC`/section-padding validation | 123 identities with boundary gaps | 39 boundary-recovery candidates; current objects remain nonmatching |
| Explicit unresolved global symbol mapping | 3 identities | All 20 relocation observations resolve; zero exact functions; no promotion |
| Historical compiler/object retry | 2 identities | Tooling-limited only; no source conclusion |
| Paired nonzero HI16/LO16 addend handling | 46 artifacts | 0 exact recoveries demonstrated; remains a separate experiment |

The bounded follow-up queue contains the 43 resolver-recovered identities:
`unverifiable_audit_001/historical_verification_queue_unverifiable_resolver_recheck_001.csv`.
It contains existing candidates only; it is not a new reconstruction batch.

## Boundary and section evidence

The audit uses the target assembly instruction count and the candidate ELF
`FUNC` symbol size. ELF `.text` section size is not treated as function size.
Of the 972 artifacts, 708 have section bytes beyond the `FUNC` symbol (padding
of 4, 8, or 12 bytes); 229 of those still have a boundary-qualified function.
This confirms that section padding must be excluded from function comparison,
while a mismatched `st_size` remains a validation failure. The 123 affected
identities require corrected source/object boundary evidence before any raw
result can qualify.

## Relocation and symbol evidence

The artifacts contain only supported relocation kinds: 964 `R_MIPS_26` records,
412 `R_MIPS_HI16` records, and 412 `R_MIPS_LO16` records. The resolver now
recognizes both `DAT_801xxxxx` and `func_0x801xxxxx`/`FUN_0x801xxxxx` forms.
This is explicit address evidence, not a guessed global or function address.
The overlay identity remains `(module, virtual address)`; the shared
`0x801d8000` load base is never used as a global namespace.

There are 412 HI16/LO16 symbol pairs and 46 artifacts with nonzero relocation
addends. None of the 51 resolver-recovered exact artifacts has a nonzero
relocation addend. The current zero-addend HI16/LO16 handling is therefore
validated for the recovered queue's evidence, but not generalized to nonzero
addends. Those 46 artifacts remain diagnostic until a paired-addend test is
implemented and validated against existing exact and known-nonmatch controls.

## Infrastructure validation

`tools/audit_historical_queue_objects.py` was rerun on the completed
100-function subsystem-simple-object-005 queue with symbol resolution enabled:
400 objects audited, 100 exact objects, zero identity/boundary failures, zero
SHA-256 failures, zero relocation failures, zero unresolved relocations, and
300 preserved nonmatches. This validates that the resolver change does not
weaken strict raw comparison or manufacture matches.

The queue is compatible with the C89 preflight. A single external WSL command
can run all four pinned historical profiles in one isolated result namespace:

```text
MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/unverifiable_audit_001/historical_verification_queue_unverifiable_resolver_recheck_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/unverifiable_resolver_recheck_001 --workers 4 --reuse --resolve-symbols
```

This keeps staging and compiler execution in the external WSL environment,
uses an explicit queue and queue-specific results directory, preserves the
four profile reports, and leaves sandbox restrictions unchanged. At the
established 004–007 throughput, 43 functions across four profiles should take
roughly 35 seconds of compiler time, subject to external WSL performance.

## Reusable matching implications

The resolver improvement can potentially unlock 43 existing candidates, but
only the fresh independent queue audit may promote them. Boundary failures,
unresolved globals, nonzero-addend relocations, SHA-256 checks, and raw
non-relocation mismatches remain separate gates. No structure, ABI, signedness,
register-allocation, delay-slot, or historical GCC 2.7.2 scheduling hypothesis
was promoted from this audit alone.

The inventory family search found 23 family groups that already contain a
verified anchor, covering 90 eligible members. Twenty-two groups are complete;
the only remaining sibling in an exact verified family is
`overlay:STAGE0D:801f64d4` in F0001, already deferred for one resolved call-word
difference. The 43-function resolver queue contains ten members in four
structural families: F0042 (2), F0122 (4), F0440 (2), and F0587 (2). The other
33 queue identities have no usable family metadata, so their source models
should not be propagated by name alone.

## Independent historical recheck and ledger reconciliation

The completed `unverifiable_resolver_recheck_001` return contains all 172 expected
objects: 43 functions across four historical profiles. The independent audit in
`historical_runs/unverifiable_resolver_recheck_001/independent_sha_boundary_audit.csv`
found 43 strict raw matches, all with exact `(module, virtual address)` identity,
independently counted target boundaries, equal target/candidate SHA-256 values,
fully resolved supported relocations, and no duplicate object references. The
43 matches are all GCC 2.7.2 rows. The other 129 objects remain nonmatching; their
106 identity/boundary failures are not counted as matches. There were zero
SHA-256 failures, zero relocation failures, and zero unresolved relocations in the
independent audit.

The separate source-provenance audit found 172/172 status rows consistent with
the queue source path, current source SHA-256, compile fingerprint, and quoted
header dependency fingerprints. The reconciler added exactly 43 new unique
module/address identities to the ledger, with no duplicate existing rows or
duplicate audit identities. The ledger now contains 413 unique verified rows;
the dynamic inventory was regenerated with 413 verified, 607 EASY, 3,600
NEEDS_RESEARCH, 153 UNVERIFIABLE, and seven preserved pilot-004 sources.

## Boundary-gap audit and bounded recovery queue

`tools/audit_boundary_gaps.py` independently reclassified the 123 identities
whose audit disposition was `boundary-evidence-gap`, covering 552 profile/object
observations. All target assembly lists had the expected start address and
contiguous four-byte instruction addresses; zero target-boundary extraction
errors or missing-symbol cases were found in this set. The evidence counts are:

| Evidence class | Observations | Function identities | Interpretation |
| --- | ---: | ---: | --- |
| ELF section padding only | 118 | 12 mixed identities | `.text` extends beyond a correctly sized `FUNC`; padding is not function bytes |
| One-word FUNC metadata delay-slot shape | 116 | 39 | `.text` reaches the target, candidate count equals target count, `FUNC` is target minus one word, and target ends `jr ra` plus delay slot |
| Candidate `.text` short | 78 | included in 72 non-queue identities | The object cannot supply the target boundary |
| Genuine size/code-generation difference | 240 | 72 | Size or candidate instruction count is not explained by padding or the delay-slot metadata shape |

The 39 identity queue candidates are in
`boundary_gap_audit_001/historical_verification_queue_boundary_recovery_001.csv`.
They use existing readable C sources only, have zero unresolved relocations in
the selecting observations, and passed the C89 compatibility preflight. They
are not promoted and are not current matches: every selecting observation was
still a strict raw nonmatch. The queue records boundary evidence so a later
recheck can compare the full target-sized `.text`; it does not truncate the
object to `st_size`, ignore mismatching bytes, or infer a boundary.

The representative `STAGE03:801de274` object demonstrates the assembler metadata
limitation: target `.text` is 96 bytes and ends with `jr ra` followed by `nop`,
the candidate disassembly has 24 instructions, while the ELF `FUNC` size is 92
bytes. The final word is therefore evidence for a metadata boundary gap, not a
reason to accept the current raw mismatch.

## Resident unresolved-symbol evidence

The three unresolved global names now have explicit resident evidence in
`unresolved_symbol_audit_001/`: `ChangeTh` is resident `MAIN:0x800d66d4` (12
bytes, BIOS wrapper), `CdControlB` is `MAIN:0x800cf14c` (280 bytes, Psy-Q/Sony
system-library classification), and `SsSeqPause` is `MAIN:0x800c6320` (40 bytes,
Psy-Q/Sony system-library classification). The addresses and sizes agree among
`exports/functions.csv`, `reference/function_classification.csv`, and the
resident executable selected by the raw manifest. The corresponding target
segment SHA-256 values are recorded in `resident_symbol_map.csv`; no executable
bytes were copied into the repository.

An explicit, evidence-backed map was applied only to the 20 unresolved-symbol
observations: eight `ChangeTh`, four `CdControlB`, and eight `SsSeqPause`.
All 20 relocations then resolved, but zero observations became raw exact and
zero functions qualified for promotion. The names are therefore identified for
future source compilation, while their current boundary and instruction
mismatches remain genuine blockers.

## Boundary-recovery queue completion

The 39-source boundary-recovery queue was executed in external Ubuntu WSL
across all four historical profiles. All 156 objects compiled and assembled;
there were zero compile failures and zero object-tool failures. Independent
strict auditing found zero exact objects and zero exact functions. All 156
objects had genuine instruction mismatches. Of these, 116 observations also
failed the authoritative ELF `FUNC` boundary check; 40 had a target-sized
boundary but remained raw nonmatching. All 156 passed independent SHA-256
consistency checks and fully resolved relocation checks. Four local intra-section `R_MIPS_26`
relocations were resolved explicitly using the `.text` section offset and
function virtual address.

The precise per-function results are in
`historical_runs/boundary_recovery_001/boundary_recovery_results.csv`. Ledger
reconciliation added zero rows, found no duplicate audit or existing identity,
and left the verified ledger at 413. No C source was modified; all 39 remain
deferred as genuine C/code-generation mismatches with boundary evidence
recorded separately.

