/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE06:0x801e1af8.
 * Evidence: initialization helper, literal table pointer 0x801e5b1c,
 * cleared animation fields, and direct selector call. */
#include "mm8_fresh_untouched_types.h"

extern void FUN_80109080(int object);

void FUN_801e1af8(int object)
{
    FUN_80109080(object);
    *(u8 *)(object + 0x26) = 8;
    *(u32 *)(object + 0x3c) = (u32)0x801e5b1c;
    *(u8 *)(object + 0x25) = 0;
    *(u8 *)(object + 0x01) = 1;
    *(u8 *)(object + 0x02) = 0;
    *(u8 *)(object + 0x03) = 0;
    *(u8 *)(object + 0x04) = 0;
    *(u8 *)(object + 0x50) = 0;
    *(u8 *)(object + 0x51) = 0;
    *(u8 *)(object + 0x52) = 0;
    FUN_8010488c(object, 0);
}

