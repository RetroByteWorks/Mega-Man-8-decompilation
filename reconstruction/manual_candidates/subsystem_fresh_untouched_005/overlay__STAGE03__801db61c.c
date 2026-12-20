/* Assembly-guided manual reconstruction. Identity: overlay:STAGE03:0x801db61c. */
#include "mm8_fresh_untouched_005_types.h"

u32 FUN_801db61c(int object, int x_delta, int y_delta, int type)
{
    u32 child;
    int dx;
    int dy;
    child = FUN_8010559c(object);
    if (child == 0)
        return child;
    *(u8 *)(child + 0) = 1;
    *(u8 *)(child + 6) = 0x3b;
    *(u8 *)(child + 7) = (u8)type;
    dx = *(u8 *)(object + 0x25) & 0x40 ? -((s8)x_delta) : (s8)x_delta;
    dy = (s8)y_delta + *(u16 *)(object + 0x12);
    *(s16 *)(child + 0xe) = (s16)(*(s16 *)(object + 0xe) + dx);
    *(s16 *)(child + 0x12) = (s16)dy;
    *(u8 *)(child + 0x25) = *(u8 *)(object + 0x25);
    return child;
}
