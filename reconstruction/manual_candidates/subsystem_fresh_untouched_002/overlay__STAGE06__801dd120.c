/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE06:0x801dd120.
 * Evidence: direct animation advance, +0x04 lifecycle byte, global
 * halfword write, and signed +0x2e cleanup branch. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801dd120(int object)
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

