/* Assembly-guided manual reconstruction; independent table-driven initializer. */
#include "mm8_verified_mechanism_pilot_001_types.h"

void FUN_80109080(int param_1)
{
    u32 index;
    u8 kind;
    u8 temporary;

    index = (u32)*(u8 *)(param_1 + 6) * 4;
    kind = DAT_801393b4[index];
    *(u8 *)(param_1 + 0x24) = DAT_80159f64[kind];
    *(u16 *)(param_1 + 0x2c) = DAT_80170348[kind];
    *(u8 *)(param_1 + 0x27) = kind;
    *(u8 *)(param_1 + 0x45) = DAT_801393b4[index + 2];
    *(u8 *)(param_1 + 0x44) = DAT_801393b4[index + 3];
    temporary = DAT_801393b4[index + 1];
    *(u8 *)(param_1 + 0x46) = 0;
    *(u8 *)(param_1 + 0x43) = 0;
    *(u8 *)(param_1 + 0x33) = 0;
    *(u8 *)(param_1 + 0x40) = 0;
    *(s32 *)(param_1 + 0x14) = 0;
    *(s32 *)(param_1 + 0x18) = 0;
    *(s32 *)(param_1 + 0x1c) = 0;
    *(s32 *)(param_1 + 0x20) = 0;
    *(u8 *)(param_1 + 0x47) = temporary;
}
