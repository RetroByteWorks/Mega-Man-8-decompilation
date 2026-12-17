/* Assembly-guided manual reconstruction correction; selector ordering evidence. */
/* Identity: overlay:STAGE0D:801e70a0. */
#include "easy_campaign_single_801e70a0_001_correction_001__mm8_easy_campaign_single_801e70a0_001_correction_001_types.h"

void FUN_801e70a0(int param_1)
{
    int mm8_codegen_temp;
    u8 selector;

    FUN_80109080();
    *(u8 *)(param_1 + 0x49) = 6u;
    selector = *(u8 *)(param_1 + 7) & 0x7f;
    *(u32 *)(param_1 + 0x4c) = 0x80060000;
    PTR_FUN_801f89bc[selector](param_1);
    mm8_codegen_temp = param_1;
    FUN_80103224(mm8_codegen_temp);
}
