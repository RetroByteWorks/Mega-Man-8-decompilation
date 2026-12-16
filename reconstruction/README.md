# MM8 reconstruction workspace

This workspace contains candidate implementations and generated build results only. Existing Ghidra exports, binaries, and projects remain outside the write path.

Directories:

- `candidates/`: candidate C implementations keyed by function key.
- `matrix_sources/`: generated, provenance-commented compile-only stubs for
  the bounded historical toolchain matrix; these are not reconstructed C.
- `include/`: minimal compatibility types and future SDK/ABI headers.
- `pilot/`: pilot manifests and source plans.
- `build/`: generated compiler output and logs; safe to delete and regenerate.
- `campaign_candidates/`: generated C candidates derived from existing exports
  for modern-GCC campaign waves. They are provisional source candidates, not
  copies of the original game or definitive reconstructions.
- `manual_candidates/`: hand-authored assembly-guided C batches. These are the
  active development lane while bulk generation is suspended.
- `analysis/reconstruction_pipeline/manual_batch_001_manifest.csv`: the first
  small assembly-guided batch. Sources carrying the manual provenance marker
  are authored from target loads, stores, control flow, and delay slots; they
  are tracked separately from generated export adaptations.

Candidate status lifecycle:

```text
unreconstructed -> reconstructed -> compilable -> matching
                                      \-> nonmatching
```

`reconstructed` means a candidate source exists. `compilable` means the configured compiler produced an object. `matching` means the canonical instruction sequence matches the target export exactly under the current comparison policy. `nonmatching` means compilation failed or the sequence differs; it is not a semantic rejection.

Modern `matching` status is separate from historical verification. Campaign
outputs are written to `analysis/reconstruction_pipeline/historical_verification_queue.csv`;
only a later historical-profile result can promote a row to
`historically-verified-candidate`.

Each manual batch is independently compiled with the modern harness and
compared in both canonical and raw lanes. New historical work belongs in an
incremental `historical_verification_queue_<batch>.csv`; use the queue runner's
`--source-root` option and never replace the completed 400-function queue.

The historical audit is split into two independent checks:
`historical_verification_results.csv` records profile-level canonical matches,
while `historical_verified_raw_audit.csv` records metadata-only raw object
comparisons against the external target. A manually authored source is not
promoted solely because a generated predecessor matched; it must pass the
small-batch compiler and raw-byte checks again.
