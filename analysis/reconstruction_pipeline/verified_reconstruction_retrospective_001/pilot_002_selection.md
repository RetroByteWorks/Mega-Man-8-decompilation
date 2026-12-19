# Verified retrospective pilot 002 selection

This bounded pilot contains five new identities. It does not force the 25-candidate limit.

The ranking was rebuilt after promotion of the 547th verified identity and now combines instruction count with branch/call complexity, memory-operation load, subsystem confidence, verified family anchors, and negative penalties for unanchored or ambiguous candidates. The two highest-ranked movement candidates were excluded because preserved hand-authored sources already exist for them; rerunning those identities would be redundant.

The selected candidates are grouped by independently supported mechanism:

| Mechanism | Candidates | Evidence |
| --- | --- | --- |
| F0089 typed-object animation initializer | `overlay:STAGE01:801e02ac`, `overlay:STAGE0D:801da3ec` | Exact cross-overlay family fingerprint, identical original disassembly shape, helper `FUN_8010488c`, explicit byte/halfword/word fields, and parent-pointer write. |
| Typed animation initializer with byte lookup | `overlay:STAGE05:801e7b58`, `overlay:STAGE05:801e5340`, `overlay:STAGE05:801e5464` | Original disassembly fixes the `DAT_801703ee` halfword, `DAT_80159f64[index]` byte lookup, helper modes 2/5/4, field widths, and cleanup writes. |

All five sources are C89-compatible, assembly-guided, and stored under the new pilot directory. No source is a constant-materialization variant, generated export, or speculative family clone.
