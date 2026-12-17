/* Assembly-guided manual reconstruction; EASY family campaign F0550. */
/* Identity: overlay:STAGE0D:801f37ec. */
#include "mm8_easy_campaign_family_F0550_001_types.h"

void FUN_801f37ec(int param_1)
{
    int iVar1;

    iVar1 = *(int *)(param_1 + 0x4c);
    FUN_801049c0(param_1);
    FUN_80104ccc(param_1);
    if (*(short *)(param_1 + 0x12) < *(short *)(iVar1 + 0x12)) {
        *(short *)(param_1 + 0x12) = *(short *)(iVar1 + 0x12);
        *(u8 *)(param_1 + 2) = 2;
        *(u8 *)(param_1 + 3) = 0;
    }
}
