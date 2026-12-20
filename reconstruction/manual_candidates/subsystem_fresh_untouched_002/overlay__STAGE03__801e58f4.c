/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801e58f4.
 * Evidence: resolved table-call contract, explicit animation mode 5,
 * and fixed-width state/velocity writes. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801e58f4(int object)
{
    int velocity;

    FUN_80107bf4(object, 0x8015e23c, 6);
    if (DAT_8015e2b0 == 0) {
        return;
    }
    FUN_8010488c(object, 5);
    *(u8 *)(object + 0x02) = 1;
    if (DAT_801c336e == 0x0b) {
        velocity = 0x00010000;
    } else {
        velocity = 0x00020000;
    }
    *(s32 *)(object + 0x14) = velocity;
    *(s32 *)(object + 0x18) = 0;
    *(u8 *)(object + 0x44) = 0x78;
}

