/* Assembly-guided manual reconstruction; EASY queue rank 1 after refresh. */
/* Identity: overlay:STAGE0D:801d892c. */
#include "easy_campaign_single_801d892c_001__mm8_easy_campaign_single_801d892c_001_types.h"

void FUN_801d892c(int param_1)
{
    int mm8_codegen_temp;
    u8 value;
    u8 selector;

    value = *(u8 *)(param_1 + 0x51);
    selector = *(u8 *)(param_1 + 0x2);
    *(u8 *)(param_1 + 0x51) = 0;
    *(u8 *)(param_1 + 0x53) = value;
    PTR_FUN_801f8154[selector](param_1);
    mm8_codegen_temp = param_1;
    FUN_80103184(mm8_codegen_temp);
    FUN_80104aec(param_1, 0x40);
}
