/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:0x801ddbf0.
 * Evidence: confirmed animation selector/advance contracts, +0x02
 * counter, signed +0x2e completion gate, and delay-slot order. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801ddbf0(int object)
{
    if (*(u8 *)(object + 0x02) == 0) {
        FUN_8010488c(object, 2);
        *(u8 *)(object + 0x02) = (u8)(*(u8 *)(object + 0x02) + 1);
    } else {
        FUN_801049c0(object);
        if (*(s16 *)(object + 0x2e) < 0 &&
            *(u8 *)(object + 0x31) == 1) {
            *(u8 *)(object + 0x01) = 1;
            *(u8 *)(object + 0x02) = 0;
        }
    }
}

