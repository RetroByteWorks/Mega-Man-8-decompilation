# Subsystem simple-object 008 selection report

This bounded source family is ranked from remaining high-confidence inventory only.
Existing candidate identities and the consolidated verified ledger were excluded.
The score is evidence triage, not a verification claim.

## Selection

Selected 42 candidates (limit 80); the batch was not padded to 100.
Subsystems: {'collision': 7, 'animation': 33, 'environmental_effect': 2}.
Families: {'?': 20, 'F0094': 2, 'F0071': 2, 'F0515': 2, 'F0103': 2, 'F0097': 2, 'F0429': 2, 'F0322': 2, 'F0501': 4, 'F0295': 2, 'F0604': 2}.
Deferred families F0018 and F0187 were excluded because their prior evidence is relocation- or compiler-sensitive.

## Historical success-rate comparison

| Batch | Functions | Strict raw matches | Rate |
|---|---:|---:|---:|
| 003 | 25 | 25 | 100% |
| 004 | 50 | 49 | 98% |
| 005 | 100 | 100 | 100% |
| 006 | 100 | 22 | 22% |
| 007 | 100 | 5 | 5% |

The decline begins when selection broadens beyond the compact wrapper and table-dispatch families calibrated in 003--005. Successful 003--005 functions averaged approximately 8--15 instructions, one call, two branches, and 1--2 relocations. The five 007 matches are the two F0414 siblings, two F0470 siblings, and one 21-instruction animation routine; all were emitted under GCC 2.7.2 with exact boundaries, hashes, and resolved relocations.

Unsuccessful 006--007 candidates are larger on average, use more branches/calls or global/table dependencies, and more often require 3+ relocations. Their recurring differences are register allocation and scheduling, structure/global representation, control-flow shape, and relocation-bearing call/table materialization. These remain deferred rather than treated as machine-code failures of the C model.

## Outputs

- Manifest: `analysis/reconstruction_pipeline/subsystem_simple_object_008_manifest.csv`
- Historical queue: `analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_008.csv`
- Full ranked inventory: `analysis/reconstruction_pipeline/subsystem_simple_object_008_candidate_ranking.csv`
- Readable C sources: `reconstruction/manual_candidates/subsystem_simple_object_008`
