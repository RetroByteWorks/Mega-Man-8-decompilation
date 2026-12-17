/* Assembly-guided manual reconstruction correction; unsigned argument evidence. */
/* Identity: overlay:STAGE0D:801d892c. */
#include "mm8_easy_campaign_single_801d892c_001_correction_001_types.h"

void FUN_801d892c(int param_1)
{
    u8 value;
    u8 selector;

    value = *(u8 *)(param_1 + 0x51);
    selector = *(u8 *)(param_1 + 2);
    *(u8 *)(param_1 + 0x51) = 0;
    *(u8 *)(param_1 + 0x53) = value;
    PTR_FUN_801f8154[selector](param_1);
    FUN_80103184(param_1);
    FUN_80104aec(param_1, 0x40u);
}
