+# Independent audit: animation pilot 001 correction 001

Audited queue: historical_verification_queue_subsystem_animation_pilot_001_correction_001.csv.

The queue contains two identities across four authorized historical profiles, for eight objects total. The independent auditor checked queue identity, external target bytes, candidate text bytes, ELF FUNC size, counted target boundary, relocation records, resolved relocation words, source SHA-256, and duplicate object references.

| Identity | Profile | Target / candidate boundary | Raw result | SHA-256 | Relocations | Promotion |
|---|---|---:|---|---|---|---|
| overlay:STAGE03:801e732c | GCC 2.7.2 | 20 / 20 instructions; 80 / 80 bytes | strict exact after resolution; 0 mismatches | target and resolved candidate equal | 5/5 resolved; 0 unresolved | promoted |
| overlay:STAGE0B:801e6dbc | GCC 2.7.2 | 20 / 20 instructions; 80 / 80 bytes | strict exact after resolution; 0 mismatches | target and resolved candidate equal | 5/5 resolved; 0 unresolved | promoted |
| both identities | GCC 2.8.0, 2.8.1, 2.95.2 | 20 target instructions / 19-instruction ELF FUNC size (76 bytes) | nonmatching; 2 mismatches | independent candidate and reported SHA agree, but resolved SHA differs from target | 5/5 resolved; 0 unresolved | not promoted |

The result set had eight compiled objects, zero duplicate object references, zero SHA failures, zero relocation failures, zero unresolved relocations, and no missing queue keys. The two exact rows are strict raw matches only after the explicitly supported MIPS relocation resolution. The six other rows remain nonmatches; their profile-level raw statuses do not weaken the two independently confirmed matches.

## Source provenance and correction comparison

Both promoted sources carry the provenance marker "Assembly-guided manual reconstruction; animation contract correction 001" and use the isolated source root reconstruction/manual_candidates/subsystem_animation_pilot_001_correction_001/.

The prior candidate source declared:

    extern int FUN_801049C0();

The corrected source declares:

    extern void FUN_801049C0(int);

The call already present in both bodies remains FUN_801049C0(param_1). No field, control-flow, constant, or structure-layout change was introduced.

Under GCC 2.7.2, the corrected objects emit the exact 20-word target sequences. For STAGE03, the sequence contains the target calls to 801e7520, 80105864, the local branch target 801e7368, 801049c0, and 80104a68, with move a0,s0 in each record-consuming call delay slot. STAGE0B has the corresponding 801e6fb0 and local 801e6df8 targets. Both use the target 24-byte frame and saved s0/ra layout. This is the exact assembly improvement established by the successful correction.

There is no independently executed historical object for the old declaration in this identity set, so no unsupported byte-for-byte delta is claimed for the prior source. The verified improvement is the corrected prototype plus the resulting strict historical output.

## Ledger result

Only overlay:STAGE03:801e732c and overlay:STAGE0B:801e6dbc were added to the verified ledger. The ledger now contains 550 rows and 550 unique module/address identities. No canonical-only result was promoted.
