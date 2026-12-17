/* Assembly-guided manual reconstruction correction; pointer-result evidence. */
/* Identity: overlay:STAGE04:801e0df8. */
#include "mm8_easy_campaign_single_801e0df8_001_correction_002_types.h"

u8 *FUN_801e0df8(int owner, u8 type, s16 x, s16 y)
{
    u8 *record;

    record = FUN_801055e4(owner);
    if (record != (u8 *)0) {
        record[0] = 1u;
        record[6] = 0x2au;
        record[7] = type;
        *(s16 *)(record + 0xe) = x;
        *(s16 *)(record + 0x12) = y;
    }
    return record;
}
