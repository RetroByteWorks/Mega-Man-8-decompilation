# Compiler variant experiment comparison

Controls and duplicate profile rows are excluded from candidate metrics.

## compiler_variant_experiment_001

- Candidate objects: `136`; boundary failures: `62`.
- Strict rows: `0`; raw-exact rows: `0`; raw-exact SHA failures: `0`.
- Independent raw deltas: `{'regressed': 94, 'unchanged': 42}`; boundary-qualified deltas: `{'regressed': 32, 'unchanged': 42}`.
- Reported nonregressions: `25`; raw improvements: `0`; similarity improvements: `0`; baseline-preserving: `25`.

## compiler_variant_experiment_002

- Candidate objects: `264`; boundary failures: `170`.
- Strict rows: `0`; raw-exact rows: `5`; raw-exact SHA failures: `5`.
- Independent raw deltas: `{'improved': 6, 'regressed': 198, 'unchanged': 60}`; boundary-qualified deltas: `{'improved': 6, 'regressed': 28, 'unchanged': 60}`.
- Reported nonregressions: `61`; raw improvements: `1`; similarity improvements: `0`; baseline-preserving: `60`.

## Decision

Experiment 002 produced one reported raw mismatch reduction among 61 nonregressions and six independent candidate reductions overall, but none increased instruction-sequence similarity or satisfied strict verification. The generic transformations are therefore not meaningful reconstruction methods. Suspend further bulk variant generation and use a bounded diagnosis-driven pilot.
