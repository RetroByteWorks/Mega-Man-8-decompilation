/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE04:0x801d881c.
 * Evidence: repeated threshold/side comparison and direct animation
 * selector contract. */
#include "mm8_fresh_untouched_002_types.h"

extern void FUN_801d889c(int object);

void FUN_801d881c(int object)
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
    FUN_801d889c(object);
}

