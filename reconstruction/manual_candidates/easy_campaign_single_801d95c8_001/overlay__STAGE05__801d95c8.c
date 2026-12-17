/* Assembly-guided manual reconstruction; EASY queue rank 2 after refresh. */
/* Identity: overlay:STAGE05:801d95c8. */
#include "mm8_easy_campaign_single_801d95c8_001_types.h"

void FUN_801d95c8(int param_1)
{
    int index;

    DAT_801c3376 = 0;
    for (index = 0; index < 4; index++)
        FUN_80103638(index, index);
    *(u8 *)(param_1 + 0x51) = 1;
    DAT_801b29a0 = 1;
    *(u8 *)(param_1 + 3) = 1;
}
