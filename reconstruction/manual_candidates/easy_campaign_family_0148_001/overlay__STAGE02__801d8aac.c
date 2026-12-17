/* Assembly-guided manual reconstruction; EASY family F0148.
 * Identity: overlay:STAGE02:801d8aac.
 * Evidence: three-member 25-instruction sibling family; only helper target
 * differs between overlays. Strict raw verification remains required.
 */
#include "mm8_easy_campaign_family_0148_001_types.h"

int FUN_801d8aac(int param_1)
{
    uint uVar1;

    uVar1 = 1;
    if ((((*(byte *)(param_1 + 0x33) & 0x30) == 0) &&
         (uVar1 = 1, 9 < *(byte *)(param_1 + 0x41) - 0x11)) &&
        (uVar1 = 1, 9 < *(byte *)(param_1 + 0x42) - 0x11)) {
        uVar1 = FUN_801d8d98();
    }
    return (int)uVar1;
}
