# Development checkpoint — 2026-12-16

This checkpoint closes the current reconstruction session without starting a
new batch.

## Verification state

Subsystem-simple-object-005 was independently audited from the external target
bytes:

- 400 compiled objects audited: 100 functions across four historical profiles.
- 100 independent strict raw-exact unique functions.
- 0 identity or ELF function-boundary failures.
- 0 independent SHA-256 failures.
- 0 relocation failures and 0 unresolved relocations accepted.
- 0 duplicate object references and 0 missing queue identities.
- Canonical historical matches remain separate: 0.

The consolidated historical ledger is now exactly 231 unique verified
functions, up from 131. Profile artifacts are not counted as separate
functions. The global audit reports 3,723 unique status artifacts, 3,675
available objects, 3,607 raw-compared artifacts, 573 strict raw-exact
artifacts, and 0 accepted unresolved relocations.

The retained evidence is under
`analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_005/`,
including the independent SHA/boundary audit, profile reports, metrics, and
completed queue view. No reconstruction batch is queued after subsystem 005.

## Version-control boundary

The project directory was audited before this checkpoint. The source,
configuration, readable C candidates, assembly exports, reference metadata,
research reports, ledgers, manifests, and verification CSV/JSON/Markdown
evidence are suitable for private version control. Local compiler installs,
PsyQ/SDK material, Ghidra database projects, build/object outputs, logs,
databases, machine-local manifests, original game media, extracted assets, and
credentials are excluded by `.gitignore` but remain on disk.

The existing `.git/` directory is empty and is not a valid repository. No Git
initialization, commit, remote creation, push, or file deletion was performed.

## Next development steps after the break

1. Review `.gitignore` and the intended private repository contents.
2. With explicit approval, initialize the local repository and inspect the
   staged file list before the first commit.
3. Create or select a private remote only after reviewing the staged paths;
   never upload external game data, SDKs, credentials, or ignored build data.
4. Clone the private repository on the laptop, install local toolchains and
   external read-only inputs separately, and verify their paths through local
   manifests.
5. Synchronize only committed source/research changes with `git pull` and
   `git push`; keep generated builds and external inputs machine-local.
6. Resume with the existing historical ledger and subsystem evidence. Do not
   start another reconstruction batch until the next task explicitly requests
   it.
