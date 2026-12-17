/* Assembly-guided manual reconstruction; fixed object-pool cleanup sweep. */
/* Identity: overlay:DEMO:801d9660. */
#include "mm8_easy_campaign_single_801d9660_001_types.h"

void FUN_801d9660(void)
{
    u8 *cursor;
    u8 *end;

    cursor = (u8 *)0x801cf848u;
    end = cursor + 0x2000;
    while (cursor < end) {
        if (cursor[0] != 0u) {
            FUN_80105864(cursor);
        }
        cursor += 0x40;
    }
}
