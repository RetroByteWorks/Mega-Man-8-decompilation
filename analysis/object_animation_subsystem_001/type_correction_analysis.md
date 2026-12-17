# Object-animation pilot and type-correction audit 001

The external pilot produced 20/20 compile-ready and object-ready historical objects across GCC 2.7.2, 2.8.0, 2.8.1, and 2.95.2. It produced zero exact objects, zero SHA-256 failures, zero relocation failures, and zero unresolved relocations.

Fifteen objects fail independent boundary qualification because their ELF `FUNC` size metadata differs from the target byte length; these are metadata failures, not waived matches. The remaining five have target-sized function metadata, but all 20 remain strict raw nonmatches.

The 26 confirmed field conflicts contain 5 width-priority and 21 signedness-priority candidates. The per-candidate table compares target and prior generated memory operations. Only rows classified `type-operation-correction-justified` are eligible for a source correction; catalogue conflicts that the previous source already emits are not rewritten.

No compile-only matrix stub is treated as readable C evidence. All source versions remain in their original paths; any corrected source must be placed in a separate campaign directory.
