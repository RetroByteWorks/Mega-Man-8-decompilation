/* Assembly-guided manual reconstruction. Identity: overlay:STAGE01:0x801e1350. */
#include "mm8_fresh_untouched_005_types.h"

u32 FUN_801e1350(int object, int x_delta, int y_delta, int type)
{
    u32 child;
    int dx;
    int dy;
    child = FUN_8010559c(object);
    if (child == 0)
        return child;
    *(u8 *)(child + 0) = 1;
    *(u8 *)(child + 6) = 0x2c;
    *(u8 *)(child + 7) = (u8)x_delta;
    dx = *(u8 *)(object + 0x25) & 0x40 ? -((s8)y_delta) : (s8)y_delta;
    dy = (s8)type + *(u16 *)(object + 0x12);
    *(s16 *)(child + 0xe) = (s16)(*(s16 *)(object + 0xe) + dx);
    *(s16 *)(child + 0x12) = (s16)dy;
    *(u8 *)(child + 0x25) = *(u8 *)(object + 0x25);
    return child;
}
