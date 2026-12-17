# Object/animation candidate ranking 001

The ranked inventory covers 270 previously attempted, non-verified functions in the object/animation candidate universe. 257 have genuine non-stack object-relative field accesses after the scanner correction; 13 are retained as tooling-limited no-evidence rows rather than silently discarded.

Confirmed fields are accessed by 174 candidates; inferred fields by 203. 66 candidates show an operation-width discrepancy against a catalogued field, and 21 show a confirmed signedness discrepancy. These are suspects for source/type corrections, not proof that the current C caused the target mismatch.

The catalogue directly explains an existing mismatch only where a candidate's observed load/store width or signedness conflicts with an independently supported field type: 26 candidates (5 width, 21 signedness). A further 61 have type-operation suspects on inferred/unknown fields and require independent confirmation. The remaining object-relative candidates require control-flow, register-allocation, delay-slot, global-address, or compiler investigation; field overlap alone does not explain their bytes.

The top 25 new targeted-reconstruction entries are in `top25_targeted_reconstruction.csv`. Existing pending queues are excluded from that new-source list; all 7 pending candidates remain marked in the full ranked inventory and are not duplicated.

The ranking is advisory. It never substitutes for independent module/address identity, ELF boundaries, SHA-256 equality, fully resolved relocations, or strict raw-byte equality.
