# Player-state subsystem pilot 001

## Scope

This is a bounded, evidence-supported pilot of ten previously unverified
`MAIN` identities. It is not a bulk campaign and does not lift the current
hold on speculative candidate generation. Every identity is tracked by module
and virtual address; no compiler-profile row is counted as a separate function.

The recovered 65-entry resident player-state table anchors the subsystem. Its
resident base is `0x8015e23c`, and its first entries cover the state-handler
range beginning at `0x8010c2bc`. The pilot selects the independently bounded
entry at `0x8010c698` plus shared helpers whose assembly has confirmed field
accesses and call contracts. The other table entries remain research targets
until their standalone boundaries and source models are independently
established.

## Evidence and dependencies

The source model uses the verified player offsets from
`analysis/subsystem_engine_recovery_001/player_structure_model.md` and the
controller evidence in `analysis/player_controller/player_controller_report.md`.
The shared contracts include the historically verified motion helpers
`0x80104c34` and `0x80104c58`, the input-normalization helper `0x801019d0`,
the facing helper `0x80110810`, and the target-table dependency at
`0x801b2980`. The new header names only fields supported by these sources and
keeps unresolved bytes explicit; it does not assert gameplay semantics for
unresolved state values.

The selected order prioritizes direct target/global writes and simple motion
helpers, followed by the paired action helpers and the recovered state-table
entry. `80110810` was not selected despite its useful evidence because the
dynamic inventory records seven prior attempts; it exceeds the three-attempt
campaign limit without a new compiler, layout, runtime, or target fact.
Verified helpers are preserved and are regression dependencies, not new pilot
identities. Complex handlers and the resident execution wrapper remain
deferred where their target object or state semantics are not sufficiently
bounded.

## Operating boundary

Each source carries the `Assembly-guided manual reconstruction` provenance
marker. The pilot has its own manifest, ranking, modern report namespace, raw
report namespace, compatibility result, and historical queue. Progress must be
read back from those reports and the reconstruction ledger; source-file counts
are not recovery counts. Each identity receives at most three evidence-backed
source-level attempts before deferral, with any retry recorded in the ledger.

The modern result, raw-byte result, and historical-profile result remain
separate statuses. A canonical match cannot be promoted to a strict raw match,
and a modern match cannot be promoted to historical verification without the
established queue and audit workflow.

## Pilot result

All ten sources pass the modern C89-compatible MIPS compile. The modern
instruction comparison reports ten nonmatches; the raw lane is blocked by the
external original-input manifest, so no raw conclusion is drawn. One
assembly-supported source correction was attempted for `801019d0` and remains
nonmatching after two total source-level attempts. The remaining nine
identities have one attempt each. The historical queue passes compatibility
validation but is preserved pending an external run because the local host
rejects the historical 32-bit compiler binaries under seccomp. No identity is
promoted, merged, or added to the consolidated verified ledger.
