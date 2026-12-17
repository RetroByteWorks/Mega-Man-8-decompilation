/* Assembly-guided manual reconstruction; EASY queue rank 1 after refresh. */
/* Identity: overlay:STAGE0D:801e70a0. */
#include "mm8_easy_campaign_single_801e70a0_001_types.h"

void FUN_801e70a0(int param_1)
{
    FUN_80109080();
    *(u8 *)(param_1 + 0x49) = 6;
    *(u32 *)(param_1 + 0x4c) = 0x80060000;
    PTR_FUN_801f89bc[*(u8 *)(param_1 + 7) & 0x7f](param_1);
    FUN_80103224(param_1);
}
