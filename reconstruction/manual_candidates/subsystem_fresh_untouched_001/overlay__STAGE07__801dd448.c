/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE07:0x801dd448.
 * Evidence: signed fixed-point halfwords +0x0e/+0x12, confirmed helper
 * call contracts, and explicit animation selection mode 0x0b. */
#include "mm8_fresh_untouched_types.h"

extern s16 DAT_801d2928;
extern s16 DAT_801d292a;

void FUN_801dd448(int object)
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

