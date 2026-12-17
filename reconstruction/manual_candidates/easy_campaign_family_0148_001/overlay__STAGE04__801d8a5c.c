/* Assembly-guided manual reconstruction; EASY family F0148.
 * Identity: overlay:STAGE04:801d8a5c.
 * Evidence: three-member 25-instruction sibling family; only helper target
 * differs between overlays. Strict raw verification remains required.
 */
#include "mm8_easy_campaign_family_0148_001_types.h"

int FUN_801d8a5c(int param_1)
{
    uint uVar1;

    uVar1 = 1;
    if ((((*(byte *)(param_1 + 0x33) & 0x30) == 0) &&
         (uVar1 = 1, 9 < *(byte *)(param_1 + 0x41) - 0x11)) &&
        (uVar1 = 1, 9 < *(byte *)(param_1 + 0x42) - 0x11)) {
        uVar1 = FUN_801d8d48();
    }
    return (int)uVar1;
}
