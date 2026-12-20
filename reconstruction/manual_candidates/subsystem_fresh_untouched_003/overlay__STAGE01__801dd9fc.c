/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:0x801dd9fc.
 * Evidence: selector/advance state machine and incremented +0x01
 * transition field. */
#include "mm8_fresh_untouched_003_types.h"

void FUN_801dd9fc(int object)
{
    if (*(u8 *)(object + 0x02) == 0) {
        FUN_8010488c(object, 1);
        *(u8 *)(object + 0x02) =
            (u8)(*(u8 *)(object + 0x02) + 1);
    } else {
        FUN_801049c0(object);
        if (*(s16 *)(object + 0x2e) < 0 &&
            *(u8 *)(object + 0x31) == 1) {
            *(u8 *)(object + 0x02) = 0;
            *(u8 *)(object + 0x01) =
                (u8)(*(u8 *)(object + 0x01) + 1);
        }
    }
}

