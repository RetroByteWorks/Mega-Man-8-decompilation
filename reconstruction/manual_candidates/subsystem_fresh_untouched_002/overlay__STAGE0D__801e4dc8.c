/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801e4dc8.
 * Evidence: repeated F0467 animation advance and lifecycle cleanup. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801e4dc8(int object)
{
    FUN_801049c0(object);
    if (*(u8 *)(object + 0x04) == 0) {
        DAT_801d2936 = 0x46;
        FUN_8010544c(object, 0x158);
        *(u8 *)(object + 0x52) = 1;
        *(u8 *)(object + 0x04) = 1;
    }
    if (*(s16 *)(object + 0x2e) < 0) {
        *(u8 *)(object + 0x02) = 0;
        *(u8 *)(object + 0x03) = 0;
        *(u8 *)(object + 0x04) = 0;
    }
}

