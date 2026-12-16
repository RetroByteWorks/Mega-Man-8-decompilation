# Assembly fallback lane

This directory is for source-controlled fallback metadata and, where
appropriate, hand-authored assembly source. A fallback is not reconstructed C
and must never change a C reconstruction count.

Allowed modes are `hand_asm` (new assembly written from the target),
`sdk_object` (a developer-supplied local SDK object), and `data_in_text` (a
documented split/layout exception). Record each unit in
`reference/assembly_fallbacks.csv` with its module, virtual address, mode,
provenance, and byte-verification result. SDK objects and original bytes stay
outside the repository. Only `exact`, `exact_with_relocations`, or an
explicitly reviewed `exact_with_unresolved_relocations` raw match may be
marked byte-verified.
