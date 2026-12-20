/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE04:0x801dfab8.
 * Evidence: +0x50 byte countdown, fixed-point halfword +0x0e,
 * and direct FUN_8010488c(object, 0). */
#include "mm8_fresh_untouched_types.h"

void FUN_801dfab8(int object)
{
    u8 timer;
    u16 position;

    timer = (u8)(*(u8 *)(object + 0x50) - 1);
    *(u8 *)(object + 0x50) = timer;
    if (timer != 0) {
        return;
    }
    *(u8 *)(object + 0x50) = 0x3c;
    *(u8 *)(object + 0x03) = 3;
    position = (u16)(0x35c0 - *(u16 *)(object + 0x0e));
    *(u16 *)(object + 0x0e) = position;
    *(u8 *)(object + 0x25) ^= 0x40;
    FUN_8010488c(object, 0);
}

