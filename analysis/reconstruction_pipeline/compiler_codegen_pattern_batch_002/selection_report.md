# Compiler code-generation pattern batch 002

This bounded four-source batch applies only the parent-pointer lifetime
correction independently verified by batch 001. A broad scan of 636 readable
unverified ranked sources found seven repeated-load signatures; three were
rejected as unrelated halfword/global or constant-materialization cases. The
four retained rows have the same structural evidence: the candidate reloads a
word pointer from one object offset, while the target loads it once and reuses
the resulting register for multiple accesses.

The batch is diagnostic, not historically verified. Existing sources are
preserved and the four new paths are the only sources queued for historical
compilation.
