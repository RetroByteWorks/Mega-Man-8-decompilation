/* Assembly-guided manual reconstruction; linked-record animation helper. */
/* Identity: overlay:STAGE05:801e53c0. */
#include "mm8_easy_campaign_single_801e53c0_001_types.h"

void FUN_801e53c0(u8 *object)
{
    u8 *record;

    record = *(u8 **)(object + 0x48);
    if (record[0] == 0u || record[6] == 0x1bu) {
        if (*(u8 **)(record + 0x48) == object) {
            *(u32 *)(object + 0xc) = *(u32 *)(record + 0xc);
            *(u32 *)(object + 0x10) = *(u32 *)(record + 0x10);
            FUN_801049c0(object);
        }
    }
}
