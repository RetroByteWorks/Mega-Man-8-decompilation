/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801deafc.
 * Evidence: verified animation advance, latch reset, and completion
 * helper sequence. */
#include "mm8_fresh_untouched_003_types.h"

void FUN_801deafc(int object)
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

