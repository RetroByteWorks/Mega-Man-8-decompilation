/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801f47b0.
 * Evidence: repeated related-record copy and shared object helper
 * contracts. */
#include "mm8_fresh_untouched_003_types.h"

void FUN_801f47b0(int object)
{
    u32 related;
    u16 flags;

    FUN_801049c0(object);
    related = *(u32 *)(object + 0x54);
    if (*(u8 *)(related + 0x00) == 0) {
        FUN_80105864(object);
    }
    *(u16 *)(object + 0x0e) = *(u16 *)(related + 0x0e);
    *(u16 *)(object + 0x12) = *(u16 *)(related + 0x12);
    *(u8 *)(object + 0x25) = *(u8 *)(related + 0x25);
    flags = *(u16 *)(related + 0x2e);
    if ((flags & 0x7fff) < 2) {
        FUN_80104a68(object);
    }
}

