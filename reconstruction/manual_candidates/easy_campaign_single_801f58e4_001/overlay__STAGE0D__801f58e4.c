/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:801f58e4.
 * Evidence: direct signed-state gate, fixed object constants, and one
 * resolved helper call from the 25-instruction target. */
#include "mm8_easy_campaign_single_801f58e4_001_types.h"

void FUN_801f58e4(int *object)
{
    FUN_801049c0(object);
    if (*(s16 *)((char *)object + 0x2e) < 0) {
        *(u8 *)((char *)object + 2) = 3;
        *(u32 *)((char *)object + 0x14) = 0xfffd0000U;
        *(u32 *)((char *)object + 0x18) = 0x0004fcf3U;
        *(u32 *)((char *)object + 0x20) = 0x4000U;
        FUN_8010544c(object, 0x1c9);
    }
}
