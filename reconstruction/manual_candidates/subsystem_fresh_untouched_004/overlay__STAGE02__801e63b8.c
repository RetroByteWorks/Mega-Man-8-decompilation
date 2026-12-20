/* Assembly-guided manual reconstruction. Identity: overlay:STAGE02:0x801e63b8. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e63b8(int object)
{
    u8 index;
    u8 delta;
    u32 source;
    u16 position;

    if (*(u8 *)(object + 1) == 0) {
        *(u8 *)(object + 0x27) = 0x71;
        *(u16 *)(object + 0x2c) = DAT_8017042a;
        index = *(u8 *)(object + 7);
        delta = *(u8 *)(0x80159f64 + index);
        source = *(u32 *)(object + 0x0c);
        *(u32 *)(object + 0x14) = 0;
        *(u32 *)(object + 0x1c) = 0;
        *(u32 *)(object + 0x18) = 0;
        *(u32 *)(object + 0x20) = 0;
        *(u8 *)(object + 0x25) = 0;
        *(u8 *)(object + 0x26) = 1;
        *(u8 *)(object + 1) = 1;
        *(u32 *)(object + 0x38) = source;
        FUN_8010488c(object, delta);
        *(u8 *)(object + 0x24) = delta;
    }
    source = *(u32 *)(object + 0x38);
    index = *(u8 *)(object + 7);
    *(u32 *)(object + 0x0c) = source;
    position = *(u16 *)(object + 0x0e);
    if (index == 0)
        position = (u16)(position - DAT_801b29a2);
    else
        position = (u16)(position + DAT_801b29a2);
    *(u16 *)(object + 0x0e) = position;
    if (DAT_801b29a2 < 0xa1)
        FUN_80104a68(object);
    else
        FUN_801058bc(object);
}
