/* Assembly-guided manual reconstruction. Identity: overlay:STAGE07:0x801de298. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801de298(int object)
{
    u32 tick;

    FUN_80104c34(object);
    FUN_801049c0(object);
    FUN_80106214(object);
    if ((*(u8 *)(object + 0x33) & 0xf0) != 0) {
        FUN_80105864(object);
    } else {
        FUN_801072a0(object);
        tick = DAT_80170574;
        if (tick == (tick / 3) * 3)
            FUN_801de344(*(s16 *)(object + 0x0e),
                         *(s16 *)(object + 0x12), 0xc,
                         *(u8 *)(object + 0x26));
        FUN_80104a68(object);
    }
}
