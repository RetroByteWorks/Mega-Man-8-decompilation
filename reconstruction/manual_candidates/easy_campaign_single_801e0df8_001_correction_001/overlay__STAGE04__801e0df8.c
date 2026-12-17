/* Assembly-guided manual reconstruction correction; parameter-width evidence. */
/* Identity: overlay:STAGE04:801e0df8. */
#include "mm8_easy_campaign_single_801e0df8_001_correction_001_types.h"

int FUN_801e0df8(int owner, u8 type, s16 x, s16 y)
{
    int record;

    record = FUN_801055e4(owner);
    if (record != 0) {
        *(u8 *)(record + 0) = 1u;
        *(u8 *)(record + 6) = 0x2au;
        *(u8 *)(record + 7) = type;
        *(s16 *)(record + 0xe) = x;
        *(s16 *)(record + 0x12) = y;
    }
    return record;
}
