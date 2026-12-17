/* Assembly-guided manual reconstruction; EASY family F0607.
 * Identity: overlay:STAGE08:801e01bc.
 * Evidence: four-member 28-instruction allocator-wrapper family with
 * identical signed-coordinate ABI, byte parameters, and object writes.
 */
#include "mm8_easy_campaign_family_0607_001_types.h"

int FUN_801e01bc(s16 param_1, s16 param_2, u8 param_3, u8 param_4)
{
    u8 uVar1;
    int iVar2;

    iVar2 = func_0x801091a4((int)param_1, (int)param_2, 0x80);
    if (iVar2 != 0) {
        *(u8 *)(iVar2 + 0x27) = 0x8a;
        uVar1 = DAT_80159fee;
        *(u8 *)(iVar2 + 0x38) = param_3;
        *(u8 *)(iVar2 + 0x26) = param_4;
        *(u8 *)(iVar2 + 0x24) = uVar1;
    }
    return iVar2;
}
