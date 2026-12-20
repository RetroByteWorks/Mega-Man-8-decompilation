/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE02:0x801ded74.
 * Evidence: +0x04 latch, signed +0x2e branch, explicit animation
 * mode 0x15, and completion-effect call. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801ded74(int object)
{
    if (*(u8 *)(object + 0x04) == 0) {
        if (*(s16 *)(object + 0x2e) < 0) {
            FUN_8010488c(object, 0x15);
            FUN_8010544c(object, 0xf0);
            *(u8 *)(object + 0x04) = 1;
        }
    } else if (*(s16 *)(object + 0x2e) < 0) {
        *(u8 *)(object + 0x02) = 0;
        *(u8 *)(object + 0x03) = 0;
        *(u8 *)(object + 0x04) = 0;
    }
}

