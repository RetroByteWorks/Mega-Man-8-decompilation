/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:0x801e0824.
 * Evidence: signed global threshold, fixed-point/integer field writes,
 * direct animation mode 0x0d, and explicit state initialization. */
#include "mm8_fresh_untouched_types.h"

void FUN_801e0824(int object)
{
    s32 value;
    s32 threshold;

    threshold = DAT_8015e248;
    value = *(s32 *)(object + 0x0c);
    if (threshold < value) {
        value = 0x00030000;
    } else {
        value = (s32)0xfffd0000;
    }
    *(s32 *)(object + 0x14) = value;
    *(s32 *)(object + 0x18) = 0x000412d0;
    *(s32 *)(object + 0x20) = 0x00003000;
    *(u8 *)(object + 0x51) = 7;
    FUN_8010488c(object, 0x0d);
    *(u8 *)(object + 0x5e) = 1;
    *(u8 *)(object + 0x00) = 1;
    *(u8 *)(object + 0x03) = 1;
}

