/* Assembly-guided manual correction; EASY family F0196 correction 002.
 * Identity: overlay:STAGE02:801e2bf0.
 * Correction evidence: materialize the status byte as an unsigned word
 * before masking, targeting the observed lbu/andi branch form.
 */
#include "mm8_easy_campaign_family_0196_001_correction_002_types.h"

bool FUN_801e2bf0(int param_1)
{
    u32 flags;

    func_0x80106214();
    flags = (u32)*(byte *)(param_1 + 0x33);
    if ((flags & 0x80U) != 0) {
        return false;
    }
    *(byte *)(param_1 + 0x43) = 1;
    *(byte *)(param_1 + 2) = 1;
    *(byte *)(param_1 + 3) = 0;
    func_0x8010488c(param_1, 3);
    *(u32 *)(param_1 + 0x20) = 0x4000;
    return true;
}
