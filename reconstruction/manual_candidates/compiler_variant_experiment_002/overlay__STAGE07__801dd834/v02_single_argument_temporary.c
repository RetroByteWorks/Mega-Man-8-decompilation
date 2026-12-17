/* Assembly-guided manual reconstruction correction; F0550 condition/literal evidence. */
/* Identity: overlay:STAGE07:801dd834. */
#include "easy_campaign_family_F0550_001_correction_001__mm8_easy_campaign_family_F0550_001_correction_001_types.h"

void FUN_801dd834(int param_1)
{
    int mm8_codegen_temp;
    int iVar1;

    iVar1 = *(int *)(param_1 + 0x4c);
    mm8_codegen_temp = param_1;
    FUN_801049c0(mm8_codegen_temp);
    FUN_80104ccc(param_1);
    if (*(short *)(param_1 + 0x12) >= *(short *)(iVar1 + 0x12)) {
        *(short *)(param_1 + 0x12) = *(short *)(iVar1 + 0x12);
        *(u8 *)(param_1 + 2) = 2u;
        *(u8 *)(param_1 + 3) = 0;
    }
}
