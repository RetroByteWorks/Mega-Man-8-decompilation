/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE08:801da2ec.
 * Evidence: 25-instruction initialization wrapper with two fixed pointer
 * constants, a masked halfword state range, and a repeated helper call. */
#include "mm8_easy_campaign_single_801da2ec_001_types.h"

void FUN_801da2ec(int *object)
{
    *(u32 *)((char *)object + 0x3c) = (u32)&DAT_801effec;
    FUN_801072a0(object);
    if ((((*(u16 *)((char *)object + 0x2e)) & 0x7fff) - 0xe) < 3) {
        *(u32 *)((char *)object + 0x3c) = (u32)&DAT_801efff0;
        FUN_801072a0(object);
    }
}
