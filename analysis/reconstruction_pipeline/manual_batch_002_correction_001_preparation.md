# Batch 002 signedness correction preparation

`overlay:STAGE05:801e7a4c` was changed from `char *` to `signed char *` after
the historical raw audit identified target `lb` versus historical `lbu`.

Modern verification is complete: the corrected source is canonical exact and
raw exact. The parent batch-002 historical reports remain unchanged. The
one-row historical queue, four-profile run plan, source/toolchain fingerprints,
and isolated results directory are ready at:

- `historical_verification_queue_batch_002_correction_001.csv`
- `historical_runs/manual_batch_002_correction_001/`

External command:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_batch_002_correction_001.csv --source-root reconstruction/manual_candidates/manual_batch_002 --results-dir analysis/reconstruction_pipeline/historical_runs/manual_batch_002_correction_001 --workers 4 --reuse
```
