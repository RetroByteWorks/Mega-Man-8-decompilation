/* Assembly-guided manual reconstruction; EASY family F0299.
 * Identity: overlay:STAGE03:801e3258.
 * Evidence: two-member 25-instruction cleanup/state-transition family with
 * identical calls, signed-bit test, byte resets, and scheduling.
 */
#include "mm8_easy_campaign_family_0299_001_types.h"

void FUN_801e3258(int param_1)
{
    func_0x80104ccc();
    if ((*(u32 *)(param_1 + 0x18) == 0) ||
        ((*(u32 *)(param_1 + 0x18) & 0x80000000U) !=
         (*(u32 *)(param_1 + 0x20) & 0x80000000U))) {
        *(u8 *)(param_1 + 2) = 0;
        *(u8 *)(param_1 + 3) = 0;
        *(u8 *)(param_1 + 4) = 0;
        func_0x8010488c(param_1, 0);
    }
}
