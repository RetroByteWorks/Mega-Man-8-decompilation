/* Assembly-guided manual reconstruction correction; pointer ABI and field widths. */
/* Identity: overlay:STAGE06:801e38c0. */
#include "mm8_easy_campaign_single_801e38c0_001_correction_001_types.h"

void FUN_801e38c0(u8 *object)
{
    int result;

    result = FUN_80107bf4(object, &DAT_8015e23c, 5);
    *(s16 *)(object + 0x12) = (result != 0) ? 0x381 : 0x380;
    if (DAT_8015e24a == 0xda0) {
        *(u8 *)(object + 0x45) = 0x28;
        *(u8 *)(object + 1) = (u8)(*(u8 *)(object + 1) + 1u);
    }
}
