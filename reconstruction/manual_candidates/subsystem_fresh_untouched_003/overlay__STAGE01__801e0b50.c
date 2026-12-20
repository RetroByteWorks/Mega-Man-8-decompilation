/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:0x801e0b50.
 * Evidence: related-record byte selection, explicit animation mode,
 * and verified animation advance. */
#include "mm8_fresh_untouched_003_types.h"

void FUN_801e0b50(int object)
{
    u32 related;
    int mode;

    related = *(u32 *)(object + 0x4c);
    if (*(u8 *)(object + 0x03) == 0) {
        mode = *(u8 *)(related + 0x52) + *(u8 *)(object + 0x07) - 1;
        FUN_8010488c(object, mode & 0xff);
        *(u8 *)(object + 0x03) = 1;
    }
    if (*(s16 *)(object + 0x2e) < 0 &&
        *(u8 *)(object + 0x02) == 0) {
        *(u8 *)(object + 0x02) = 0;
    }
    FUN_801049c0(object);
}

