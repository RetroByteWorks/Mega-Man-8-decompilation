/* Assembly-guided manual reconstruction. Identity: overlay:STAGE07:0x801dec50. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801dec50(int object)
{
    u8 index;

    if (*(u8 *)(object + 1) == 0) {
        *(u8 *)(object + 1) = 1;
        *(u8 *)(object + 0x27) = 0x8d;
        *(u16 *)(object + 0x2c) = DAT_80170462;
        *(u8 *)(object + 0x24) = DAT_801629f1;
        if (DAT_801c3371 == 4)
            *(u8 *)(object + 0x24) = (u8)(DAT_801629f1 + 1);
        index = *(u8 *)(object + 7);
        *(u8 *)(object + 0x26) = 7;
        *(u8 *)(object + 0x25) = 0;
        *(u16 *)(object + 0x2e) = DAT_801e0bdc[index];
    }
    if (FUN_801047c8(object) != 0)
        FUN_80104a68(object);
    else
        FUN_801058bc(object);
}
