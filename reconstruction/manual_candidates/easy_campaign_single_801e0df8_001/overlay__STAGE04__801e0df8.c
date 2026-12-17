/* Assembly-guided manual reconstruction; EASY queue rank 1 after refresh. */
/* Identity: overlay:STAGE04:801e0df8. */
#include "mm8_easy_campaign_single_801e0df8_001_types.h"

int FUN_801e0df8(int owner, int type, int x, int y)
{
    int record;

    record = FUN_801055e4(owner);
    if (record != 0) {
        *(u8 *)(record + 0) = 1;
        *(u8 *)(record + 6) = 0x2a;
        *(u8 *)(record + 7) = (u8)type;
        *(s16 *)(record + 0xe) = (s16)x;
        *(s16 *)(record + 0x12) = (s16)y;
    }
    return record;
}
