/* Assembly-guided manual reconstruction correction; pointer-return ABI. */
/* Identity: overlay:STAGE04:801db2c8. */
#include "mm8_easy_campaign_single_801db2c8_001_correction_001_types.h"

void FUN_801db2c8(u8 *object)
{
    u8 *record;

    record = FUN_801056f4();
    if (record != (u8 *)0) {
        record[0] = 1u;
        record[6] = 0x0du;
        *(u32 *)(record + 0xc) = *(u32 *)(object + 0xc);
        record[1] = 0u;
        *(u32 *)(record + 0x10) = *(u32 *)(object + 0x10) + 0x180000u;
    }
    FUN_80105864(object);
}
