# Diagnosis batch 003 versus batch 004

Both batches contain the same 2 module/address identities and 8 historical objects each.

Batch 003 left instruction words 3, 8, and 12 different: branch polarity, then the two swapped `addiu` constants. Batch 004 removes all three differences for both identities under GCC 2.7.2. The 2.8 profiles produce the same strict result; GCC 2.95.2 retains its separate register-allocation mismatch.

The width correction changes the `DAT_801d2928` materialization to the target signed-halfword form. The branch correction changes the target opcode and fall-through body order. The five HI16/LO16/R_MIPS_26 relocations remain resolved in both batches and are not part of the correction.

Promotion still requires exact identity, ELF boundary, raw bytes, resolved-byte SHA-256 equality, and zero unresolved relocations.
