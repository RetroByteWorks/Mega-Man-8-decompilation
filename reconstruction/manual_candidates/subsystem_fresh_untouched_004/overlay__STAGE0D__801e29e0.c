/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0D:0x801e29e0. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e29e0(int object)
{
    u32 related;

    FUN_801049c0(object);
    if (*(s16 *)(object + 0x2e) < 0) {
        related = *(u32 *)(object + 0x4c);
        if (*(u8 *)(related + 0) != 0 &&
            *(u8 *)(related + 6) == 0x35 &&
            *(u8 *)(object + 7) == 0)
            *(u8 *)(related + 0x5e) = 1;
        FUN_80105864(object);
    } else if ((DAT_80170574 & 1) != 0) {
        FUN_80104a68(object);
    }
}
