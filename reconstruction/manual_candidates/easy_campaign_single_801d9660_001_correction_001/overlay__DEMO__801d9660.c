/* Assembly-guided manual reconstruction correction; explicit bounded sweep. */
/* Identity: overlay:DEMO:801d9660. */
#include "mm8_easy_campaign_single_801d9660_001_correction_001_types.h"

void FUN_801d9660(void)
{
    u8 *cursor;
    u8 *end;

    cursor = &DAT_801cf848;
    end = cursor + 0x2000;
    if (cursor < end) {
        do {
            if (cursor[0] != 0u) {
                FUN_80105864(cursor);
            }
            cursor += 0x40;
        } while (cursor < end);
    }
}
