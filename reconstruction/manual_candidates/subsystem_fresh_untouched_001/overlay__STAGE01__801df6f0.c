/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:0x801df6f0.
 * Evidence: signed +0x2e branch, global threshold DAT_8015e248,
 * explicit fields +0x14/+0x18/+0x20, and animation mode 0x1c. */
#include "mm8_fresh_untouched_types.h"

void FUN_801df6f0(int object)
{
    s32 threshold;
    s32 value;

    threshold = DAT_8015e248;
    if (*(s16 *)(object + 0x2e) < 0) {
        *(u8 *)(object + 0x51) = 1;
        *(u8 *)(object + 0x52) = 0x33;
        value = *(s32 *)(object + 0x0c);
        *(u8 *)(object + 0x25) = (u8)((threshold < value) ? 0x40 : 0);
        FUN_8010488c(object, 0x19);
        *(u8 *)(object + 0x02) = 0;
        *(u8 *)(object + 0x03) = 0;
        *(u8 *)(object + 0x04) = 0;
    }
}

