/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801f3400.
 * Evidence: repeated movement-family geometry call, signed fixed-point
 * accesses, and explicit animation/movement helper contracts. */
#include "mm8_fresh_untouched_types.h"

extern s16 DAT_801d2928;
extern s16 DAT_801d292a;

void FUN_801f3400(int object)
{
    int result;
    int x;
    int y;
    int width;
    int height;

    x = *(s16 *)(object + 0x0e);
    y = *(s16 *)(object + 0x12);
    width = DAT_801d2928 + *(s16 *)(object + 0x4a);
    height = DAT_801d292a + 0xd0;
    result = FUN_80104db0(x, y, width, height);
    FUN_80105120(object, 0x400, result & 0xff);
    *(u8 *)(object + 0x43) = 1;
    FUN_8010488c(object, 0x0b);
    FUN_8010544c(object, 0x1a9);
}

