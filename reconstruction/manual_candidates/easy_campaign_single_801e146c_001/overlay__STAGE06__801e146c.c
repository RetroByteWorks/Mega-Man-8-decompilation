/* Assembly-guided manual reconstruction; allocator/object-wrapper sibling. */
/* Identity: overlay:STAGE06:801e146c. */
#include "mm8_easy_campaign_single_801e146c_001_types.h"

void FUN_801e146c(u8 *object, u8 kind)
{
    u8 *record;

    record = FUN_80105770();
    if (record != (u8 *)0) {
        record[0] = 1u;
        record[6] = 0x2cu;
        record[7] = kind;
        *(u16 *)(record + 0xe) = *(u16 *)(object + 0xe);
        *(u16 *)(record + 0x12) = *(u16 *)(object + 0x12);
        *(u32 *)(record + 0x38) = (u32)object;
    }
}
