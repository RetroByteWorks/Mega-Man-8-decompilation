# Verified retrospective pilot 002 forensic closeout

Pilot 002 is closed as a negative historical experiment. Existing artifacts contain 20 compiled objects across four profiles; all rows are nonmatching, with zero strict raw or canonical matches.

## Independent audit

- Objects/functions/profiles: 20/5/4.
- Boundary failures: 20/20; boundary-qualified objects: 0.
- SHA-256 failures: 0; relocation failures: 0; unresolved relocations: 0.
- Source provenance failures: 0; source-dependency SHA failures: 0.
- Raw mismatches: 540 total; instruction-count deltas: {-1: 2, -3: 6, 2: 12}.
- Every row has a zero compile/object return code, matching source provenance, and a stable profile fingerprint. Each profile has one configuration fingerprint across its five objects.

## Mechanism findings

The two F0089 candidates are the closest mechanism. Their target boundary is 29 instructions; GCC 2.7.2 emits 28, while GCC 2.8.0, 2.8.1, and 2.95.2 emit 26. The first raw divergence is instruction 4 in every profile: historical GCC materializes `1` with `li`/`addiu` where the target uses `ori`, then the source fails to preserve the target's second long-lived constant/register (`s2`). The resulting missing save/restore and changed call delay-slot store shift the remainder. The pair is identical across overlays, confirming a reusable source/backend issue rather than an address or relocation problem.

The three typed animation initializers all diverge at instruction 0 because the source-created `value` temporary remains live across the helper call. Historical GCC allocates an extra saved register and an 0x20-byte frame, while the target uses an 0x18-byte frame and schedules the byte-field store in the call delay slot. They are 2 instructions longer than target in all four profiles; raw mismatches range from 26 to 30. Their table/global addresses, field widths, helper modes, and relocations are correct, but sequencing and register lifetime are not.

The repeated mismatch is therefore not a constant-only problem. It combines backend-sensitive constant materialization, local lifetime, frame allocation, and call delay-slot scheduling. Structure field offsets and access widths are broadly correct in the typed initializer group; the boundary failure is caused by generated instruction shape.

## Per-object divergence table

| Identity | Profile | Target/candidate | First divergent instruction | Raw mismatches | Boundary delta | Classification |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `overlay:STAGE01:801e02ac` | `gcc-2.7.2-psx-o2-g0` | 29/28 (-1) | 4 | 24 | -4 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |
| `overlay:STAGE01:801e02ac` | `gcc-2.8.0-psx-o2-g0` | 29/26 (-3) | 4 | 25 | -12 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |
| `overlay:STAGE01:801e02ac` | `gcc-2.8.1-psx-o2-g0` | 29/26 (-3) | 4 | 25 | -12 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |
| `overlay:STAGE01:801e02ac` | `gcc-2.95.2-psx-o2-g0` | 29/26 (-3) | 4 | 25 | -12 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |
| `overlay:STAGE05:801e5340` | `gcc-2.7.2-psx-o2-g0` | 32/34 (+2) | 0 | 26 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e5340` | `gcc-2.8.0-psx-o2-g0` | 32/34 (+2) | 0 | 30 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e5340` | `gcc-2.8.1-psx-o2-g0` | 32/34 (+2) | 0 | 30 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e5340` | `gcc-2.95.2-psx-o2-g0` | 32/34 (+2) | 0 | 30 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e5464` | `gcc-2.7.2-psx-o2-g0` | 32/34 (+2) | 0 | 26 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e5464` | `gcc-2.8.0-psx-o2-g0` | 32/34 (+2) | 0 | 30 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e5464` | `gcc-2.8.1-psx-o2-g0` | 32/34 (+2) | 0 | 30 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e5464` | `gcc-2.95.2-psx-o2-g0` | 32/34 (+2) | 0 | 30 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e7b58` | `gcc-2.7.2-psx-o2-g0` | 30/32 (+2) | 0 | 26 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e7b58` | `gcc-2.8.0-psx-o2-g0` | 30/32 (+2) | 0 | 28 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e7b58` | `gcc-2.8.1-psx-o2-g0` | 30/32 (+2) | 0 | 28 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE05:801e7b58` | `gcc-2.95.2-psx-o2-g0` | 30/32 (+2) | 0 | 28 | +8 bytes | function-boundary/instruction-count;stack-frame/register-lifetime;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;typed-animation-initializer-sequencing |
| `overlay:STAGE0D:801da3ec` | `gcc-2.7.2-psx-o2-g0` | 29/28 (-1) | 4 | 24 | -4 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |
| `overlay:STAGE0D:801da3ec` | `gcc-2.8.0-psx-o2-g0` | 29/26 (-3) | 4 | 25 | -12 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |
| `overlay:STAGE0D:801da3ec` | `gcc-2.8.1-psx-o2-g0` | 29/26 (-3) | 4 | 25 | -12 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |
| `overlay:STAGE0D:801da3ec` | `gcc-2.95.2-psx-o2-g0` | 29/26 (-3) | 4 | 25 | -12 bytes | function-boundary/instruction-count;constant-materialization;call-delay-slot/scheduling;structure-field-access/order;F0089-initializer-sequencing |

## Closeness and correction decision

The F0089 pair is sufficiently close for one diagnosis-driven source correction because it has exact cross-overlay family evidence, a stable first divergence, a one-instruction deficit under the preferred GCC 2.7.2 profile, and a clearly identified missing constant lifetime. The typed animation group is not approved for a correction yet: all three share the same two-instruction frame/lifetime defect, and changing the temporary or statement order without a compiler-backed semantic reason would create speculative variants.

No correction source or new historical queue was generated. Any future F0089 correction must be a single bounded source revision, independently modern-compiled, then queued alone and audited before promotion.

## Comparison and ranking update

The verified population remains 547 identities. Its median instruction count is 15; 409 verified functions are at most 18 instructions, yet Pilot 002 produced zero matches. This reinforces that instruction count is only a weak prior. Pilot 002 adds a negative signal for helper-call candidates whose expected target relies on a call delay-slot store or a value live across the call.

This result is consistent with the previously closed broad-family negative experiment (360 objects, zero matches) and correction 001 (40 objects, zero matches, 188 raw mismatches unchanged by unsigned-literal edits). It differs from retrospective Pilot 001, where the fixed-stride byte-pool scan produced one strict raw-exact identity under GCC 2.7.2. The contrast supports ranking direct, independently recoverable control flow above structural or initializer-family resemblance.

The evidence-weighted ranking remains appropriate, but its family/mechanism bonus should be split: exact family identity and explicit source-level register-lifetime evidence should rank separately. Add a backend-schedule risk penalty for helper-call delay-slot dependence, and require boundary-qualified historical evidence before a family bonus is treated as high confidence.

## Recommended next strategy

Pause typed animation-initializer variants. Prepare at most one F0089 diagnosis-driven correction using explicit long-lived constants and source order that exposes the target's two constant registers; do not alter the three STAGE05 sources. If that correction fails to boundary-qualify under GCC 2.7.2, abandon this mechanism and rank the next candidates by independent direct semantics, no helper calls, fixed field widths, and no source temporary live across a call.

Detailed per-object evidence is in `analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_002/pilot_002_forensic_audit.csv`. The independent audit input is `independent_sha_boundary_audit.csv`. The ledger standard remains strict raw exactness; no identity was promoted and the expected ledger count remains 547.
