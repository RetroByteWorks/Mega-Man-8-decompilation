/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801eed3c.
 * Evidence: repeated related-record lifecycle and shared helper
 * contracts. */
#include "mm8_fresh_untouched_003_types.h"

void FUN_801eed3c(int object)
{
    u32 related;

    related = *(u32 *)(object + 0x4c);
    if (*(u8 *)(related + 0x00) == 0 ||
        *(u8 *)(related + 0x06) != 0x48) {
        FUN_80105864(object);
        return;
    }
    *(u32 *)(object + 0x0c) = *(u32 *)(related + 0x0c);
    *(u32 *)(object + 0x10) = *(u32 *)(related + 0x10);
    *(u8 *)(object + 0x25) = *(u8 *)(related + 0x25);
    FUN_801049c0(object);
    if (*(u8 *)(related + 0x2e) == 2) {
        FUN_80104a68(object);
    }
}

