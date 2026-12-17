/* Assembly-guided manual reconstruction; EASY family F0148.
 * Identity: overlay:STAGE0B:801d8b30.
 * Evidence: three-member 25-instruction sibling family; only helper target
 * differs between overlays. Strict raw verification remains required.
 */
#include "mm8_easy_campaign_family_0148_001_types.h"

int FUN_801d8b30(int param_1)
{
    uint uVar1;

    uVar1 = 1;
    if ((((*(byte *)(param_1 + 0x33) & 0x30) == 0) &&
         (uVar1 = 1, 9 < *(byte *)(param_1 + 0x41) - 0x11)) &&
        (uVar1 = 1, 9 < *(byte *)(param_1 + 0x42) - 0x11)) {
        uVar1 = FUN_801d8e1c();
    }
    return (int)uVar1;
}
