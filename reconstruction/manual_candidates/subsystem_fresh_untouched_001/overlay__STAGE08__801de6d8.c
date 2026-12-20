/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE08:0x801de6d8.
 * Evidence: +0x4c referenced record, +0x57 flag, +0x25 mask,
 * and direct animation selection with mode 0x1c. */
#include "mm8_fresh_untouched_types.h"

void FUN_801de6d8(int object)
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

