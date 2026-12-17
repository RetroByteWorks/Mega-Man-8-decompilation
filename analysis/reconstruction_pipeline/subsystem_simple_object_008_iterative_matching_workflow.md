# Iterative C matching workflow: subsystem-simple-object-008

Large-scale candidate generation is suspended. This workflow operates only on
existing readable C, preserves the original source, and creates bounded
variant queues.

## Evidence loop

1. Run `tools/analyze_historical_mismatches.py` on a completed historical
   result set. It records raw mismatch words, first differing instruction,
   token-level target/candidate alignment, register allocation, delay-slot
   scheduling, calling-convention status, structure offsets, relocation count,
   and mismatch categories.
2. Rank only existing nonmatches by the preferred GCC 2.7.2 raw distance and
   sequence similarity. Other profiles remain comparison controls.
3. For each candidate, validate the target boundary and signature against the
   ELF `FUNC` report, then compare signedness and width (`lb/lbu`, `lh/lhu`,
   stores), constants (`ori/addiu/li`), expression order, field offsets, and
   call arguments.
4. Write a readable C variant beside the original with an explicit evidence
   marker. Variants contain no assembly instructions and do not overwrite the
   source candidate.
5. Apply a correction only to the explicitly related family members. Every
   member receives its own modern compile, compatibility result, historical
   object, and independent raw audit; family propagation never promotes a
   member by analogy.
6. Queue only the variant sources in a new queue-specific results directory.
   A compile failure or object failure remains infrastructure/source failure;
   only a fully compared object can be nonmatching or exact.

## Current controlled pilot

The 20 variants in
`reconstruction/manual_candidates/subsystem_simple_object_008_pilot_001/`
cover four evidence-backed transformations:

- table-index scale correction for four selector-table siblings;
- unsigned state/constant materialization for nine state handlers;
- unsigned constant materialization for six related handlers;
- explicit early-return control flow for one collision routine.

The family map is
`subsystem_simple_object_008_pilot_001_family_propagation.json`, and it marks
independent verification as required. The original 008 C remains unchanged.

The pilot has 20/20 modern compilations and objects, 20/20 C89 compatibility
results, and zero promoted matches so far. Its historical queue is isolated
from the completed 168-object report.
