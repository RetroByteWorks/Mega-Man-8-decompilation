/* Assembly-guided manual correction; EASY family F0299 correction 001.
 * Identity: overlay:STAGE0D:801de998.
 * Correction evidence: split the zero case from the high-bit comparison so
 * the mask load follows the zero branch, matching target scheduling.
 */
#include "mm8_easy_campaign_family_0299_001_correction_001_types.h"

void FUN_801de998(int param_1)
{
    u32 mask;

    func_0x80104ccc();
    if (*(u32 *)(param_1 + 0x18) == 0) {
        *(u8 *)(param_1 + 2) = 0;
        *(u8 *)(param_1 + 3) = 0;
        *(u8 *)(param_1 + 4) = 0;
        func_0x8010488c(param_1, 0);
    } else {
        mask = 0x80000000U;
        if (((*(u32 *)(param_1 + 0x18) & mask) !=
             (*(u32 *)(param_1 + 0x20) & mask))) {
            *(u8 *)(param_1 + 2) = 0;
            *(u8 *)(param_1 + 3) = 0;
            *(u8 *)(param_1 + 4) = 0;
            func_0x8010488c(param_1, 0);
        }
    }
}
