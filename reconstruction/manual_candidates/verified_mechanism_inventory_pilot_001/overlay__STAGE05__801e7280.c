/* Assembly-guided manual reconstruction; byte flag and fixed-point motion. */
#include "mm8_verified_mechanism_pilot_001_types.h"

void FUN_801e7280(int param_1)
{
    s32 velocity;
    u32 vertical;

    vertical = (*(u8 *)(param_1 + 0x48) == 1) ? 0x18000 : 0;
    if (*(u8 *)(param_1 + 0x43) == 0) {
        velocity = *(s32 *)(param_1 + 0x3c) + *(s32 *)(param_1 + 0x1c);
        vertical += (u32)velocity;
        *(s32 *)(param_1 + 0x3c) = velocity;
    }
    *(u32 *)(param_1 + 0x14) = vertical;
    *(s32 *)(param_1 + 0x18) = *(s32 *)(param_1 + 0x18) - *(s32 *)(param_1 + 0x20);
    *(s32 *)(param_1 + 0xc) = *(s32 *)(param_1 + 0xc) + *(s32 *)(param_1 + 0x14);
    *(s32 *)(param_1 + 0x10) = *(s32 *)(param_1 + 0x10) - *(s32 *)(param_1 + 0x18);
}
