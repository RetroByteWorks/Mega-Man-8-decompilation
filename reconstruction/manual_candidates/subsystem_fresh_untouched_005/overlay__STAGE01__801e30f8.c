/* Assembly-guided manual reconstruction. Identity: overlay:STAGE01:0x801e30f8. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801e30f8(int object)
{
    u32 child;
    child = FUN_8010559c(object);
    if (child != 0) {
        *(u8 *)(child + 6) = 0x2c;
        *(u8 *)(child + 0) = 1;
        *(u8 *)(child + 7) = 2;
        *(u32 *)(child + 0xc) = *(u32 *)(object + 0xc);
        *(u32 *)(child + 0x10) = *(u32 *)(object + 0x10);
        *(u8 *)(object + 0x51) = 1;
        *(u32 *)(object + 0x1c) = child;
        *(u8 *)(0x801b29a0) = (u8)(*(u8 *)(0x801b29a0) + 1);
    }
}
