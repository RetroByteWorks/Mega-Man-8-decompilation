/* Assembly-guided manual reconstruction. Identity: overlay:STAGE01:0x801db278. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801db278(int object)
{
    u32 child;
    child = FUN_8010559c(object);
    if (child != 0) {
        *(u8 *)(child + 0) = 1;
        *(u8 *)(child + 6) = 0xa;
        *(u8 *)(child + 7) = 2;
        *(u32 *)(child + 0xc) = *(u32 *)(object + 0xc);
        *(u32 *)(child + 0x10) = *(u32 *)(object + 0x10) - 0x80000;
        *(u32 *)(child + 0x14) = *(u32 *)(object + 0x14);
        *(u8 *)(child + 0x25) = (u8)(*(u8 *)(object + 0x25) ^ 0x40);
    }
}
