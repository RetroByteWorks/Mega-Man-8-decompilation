/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801da3a4.
 * Evidence: repeated animation selector/advance state machine and
 * confirmed helper contracts. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801da3a4(int object)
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

