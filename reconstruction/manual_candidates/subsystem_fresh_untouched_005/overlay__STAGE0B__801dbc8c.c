/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0B:0x801dbc8c. */
#include "mm8_fresh_untouched_005_types.h"

u32 FUN_801dbc8c(int object)
{
    u32 child;
    int mirror;
    mirror = *(u8 *)(object + 0x25) & 0x40;
    child = FUN_8010559c(object);
    if (child != 0) {
        *(u8 *)(child + 0) = 1;
        *(u8 *)(child + 6) = 0x11;
        *(u8 *)(child + 7) = (u8)((*(u8 *)(object + 7) & 0x80) | 8);
        *(s16 *)(child + 0xe) = (s16)(*(s16 *)(object + 0xe) +
                                     (mirror ? 0x10 : -0x10));
        *(u16 *)(child + 0x12) = (u16)(*(u16 *)(object + 0x12) - 5);
        *(u8 *)(child + 0x25) = *(u8 *)(object + 0x25);
        *(u32 *)(child + 0x54) = object;
        *(u32 *)(child + 0x14) = *(u32 *)(object + 0x14);
        child = FUN_801091a4(*(s16 *)(object + 0xe) +
                             (mirror ? 0xe : -0xe),
                             (s16)(*(u16 *)(object + 0x12) - 5), 0);
        if (child != 0) {
            *(u8 *)(child + 0x26) = 4;
            *(u8 *)(child + 0x39) = 1;
        }
    }
    return child;
}
