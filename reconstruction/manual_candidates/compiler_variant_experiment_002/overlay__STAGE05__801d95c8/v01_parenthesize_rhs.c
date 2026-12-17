/* Assembly-guided manual reconstruction correction; unsigned loop/state evidence. */
/* Identity: overlay:STAGE05:801d95c8. */
#include "easy_campaign_single_801d95c8_001_correction_001__mm8_easy_campaign_single_801d95c8_001_correction_001_types.h"

void FUN_801d95c8(int param_1)
{
    u32 index;
    u32 state;

    DAT_801c3376 = 0;
    index = 0;
    while (index < 4u) {
        FUN_80103638((int)index, (int)index);
        index = (index + 1u);
    }
    state = 1u;
    *(u8 *)(param_1 + 0x51) = (u8)state;
    DAT_801b29a0 = (u8)state;
    *(u8 *)(param_1 + 3) = (u8)state;
}
