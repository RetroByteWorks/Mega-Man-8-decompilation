/* Assembly-guided manual correction; EASY family F0196 correction 001.
 * Identity: overlay:STAGE02:801e2bf0.
 * Correction evidence: early return avoids preserving a boolean local across
 * the helper call, matching the target's 24-byte frame and direct constants.
 */
#include "mm8_easy_campaign_family_0196_001_correction_001_types.h"

bool FUN_801e2bf0(int param_1)
{
    func_0x80106214();
    if ((*(byte *)(param_1 + 0x33) & 0x80) != 0) {
        return false;
    }
    *(byte *)(param_1 + 0x43) = 1;
    *(byte *)(param_1 + 2) = 1;
    *(byte *)(param_1 + 3) = 0;
    func_0x8010488c(param_1, 3);
    *(u32 *)(param_1 + 0x20) = 0x4000;
    return true;
}
