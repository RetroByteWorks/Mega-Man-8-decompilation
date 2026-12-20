/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801ed2f8.
 * Evidence: F0612 animation timer/flag wrapper and direct selector call. */
#include "mm8_fresh_untouched_types.h"

void FUN_801ed2f8(int object)
{
    u8 flag;
    u8 mask;

    flag = *(u8 *)(*(u32 *)(object + 0x4c) + 0x57);
    mask = *(u8 *)(object + 0x25);
    if (flag == 0) {
        if ((mask & 0x40) == 0) {
            *(u8 *)(object + 0x50) = 0x1e;
        } else {
            *(u8 *)(object + 0x50) = 1;
        }
    } else if ((mask & 0x40) == 0) {
        *(u8 *)(object + 0x50) = 1;
    } else {
        *(u8 *)(object + 0x50) = 0x1e;
    }
    FUN_8010488c(object, 0x1c);
}

