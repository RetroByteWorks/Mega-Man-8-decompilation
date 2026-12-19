/* Assembly-guided manual reconstruction; structural global/object arithmetic. */
#include "mm8_verified_mechanism_pilot_001_types.h"

void FUN_801ddb94(int param_1)
{
    u16 x_origin;
    u16 y_origin;
    u32 *parent;
    s32 x_delta;
    s32 y_delta;

    x_origin = DAT_801d2928;
    y_origin = DAT_801d292a;
    parent = *(u32 **)(param_1 + 0x54);
    x_delta = ((s32)(x_origin + *(u16 *)((u8 *)parent + 2)) << 16) -
              *(s32 *)(param_1 + 0xc);
    y_delta = *(s32 *)(param_1 + 0x10) -
              ((s32)(y_origin + *(u16 *)((u8 *)parent + 4)) << 16);
    *(u8 *)(param_1 + 3) = 1;
    *(s32 *)(param_1 + 0x14) = x_delta / 0x14;
    *(s32 *)(param_1 + 0x18) = y_delta / 0x14;
}
