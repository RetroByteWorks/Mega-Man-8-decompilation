/* Assembly-guided manual reconstruction. Identity: overlay:STAGE04:0x801e344c. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e344c(int object)
{
    u32 related;

    related = *(u32 *)(object + 0x58);
    if (*(u8 *)(related + 0) == 0 || *(u8 *)(related + 6) != 0x35 ||
        *(u8 *)(related + 0x56) == 0) {
        *(u8 *)(object + 0x56) = 0;
        FUN_80105864(object);
    } else if (*(u8 *)(related + 1) == 3) {
        *(u16 *)(object + 0x0e) = *(u16 *)(related + 0x34);
        *(u16 *)(object + 0x12) = *(u16 *)(related + 0x36);
        if (*(u8 *)(object + 7) == 1) {
            FUN_80103184(object);
            if ((DAT_80170574 & 1) != 0)
                FUN_80104a68(object);
        }
    }
}
