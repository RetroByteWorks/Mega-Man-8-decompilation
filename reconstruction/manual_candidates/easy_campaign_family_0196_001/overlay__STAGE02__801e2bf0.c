/* Assembly-guided manual reconstruction; EASY family F0196.
 * Identity: overlay:STAGE02:801e2bf0.
 * Evidence: six-member 25-instruction sibling family with identical frame,
 * calls, field writes, constants, and control flow.
 */
#include "mm8_easy_campaign_family_0196_001_types.h"

bool FUN_801e2bf0(int param_1)
{
    bool bVar1;

    func_0x80106214();
    bVar1 = (*(byte *)(param_1 + 0x33) & 0x80) == 0;
    if (bVar1) {
        *(byte *)(param_1 + 0x43) = 1;
        *(byte *)(param_1 + 2) = 1;
        *(byte *)(param_1 + 3) = 0;
        func_0x8010488c(param_1, 3);
        *(u32 *)(param_1 + 0x20) = 0x4000;
    }
    return bVar1;
}
