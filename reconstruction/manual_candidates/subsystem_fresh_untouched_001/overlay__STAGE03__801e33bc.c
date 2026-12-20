/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801e33bc.
 * Evidence: direct animation advancement, latch byte +0x32, and
 * signed +0x2e state transition. */
#include "mm8_fresh_untouched_types.h"

extern void FUN_80111ef8(int type, int value);

void FUN_801e33bc(int object)
{
    FUN_801049c0(object);
    if (*(u8 *)(object + 0x32) != 0) {
        *(u8 *)(object + 0x51) = 0;
        FUN_8010544c(object, 0xa7);
        FUN_80111ef8(3, 3);
    }
    if (*(s16 *)(object + 0x2e) < 0) {
        *(u8 *)(object + 0x03) = 2;
        *(u8 *)(object + 0x50) = 0x3c;
    }
}

