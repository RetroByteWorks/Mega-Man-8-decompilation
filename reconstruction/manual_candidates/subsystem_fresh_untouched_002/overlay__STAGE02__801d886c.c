/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE02:0x801d886c.
 * Evidence: +0x51/+0x25 state comparison, threshold contract,
 * explicit animation selector, and resolved local continuation. */
#include "mm8_fresh_untouched_002_types.h"

extern void FUN_801d88ec(int object);

void FUN_801d886c(int object)
{
    s32 threshold;
    s32 value;
    u8 side;

    *(u8 *)(object + 0x03) = 1;
    if (*(u8 *)(object + 0x51) != 0) {
        threshold = DAT_8015e248;
        value = *(s32 *)(object + 0x0c);
        side = (u8)((threshold < value) ? 1 : 0);
        side = (u8)(side << 6);
        if (side != *(u8 *)(object + 0x25)) {
            *(u8 *)(object + 0x03) = 2;
            *(u8 *)(object + 0x04) = 0;
        }
        *(u8 *)(object + 0x51) = 0;
    }
    *(s32 *)(object + 0x18) = 0;
    FUN_8010488c(object, 0);
    FUN_801d88ec(object);
}

