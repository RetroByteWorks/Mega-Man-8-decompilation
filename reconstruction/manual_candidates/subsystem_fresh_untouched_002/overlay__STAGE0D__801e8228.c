/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801e8228.
 * Evidence: repeated +0x04 latch handler and explicit animation mode. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801e8228(int object)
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

