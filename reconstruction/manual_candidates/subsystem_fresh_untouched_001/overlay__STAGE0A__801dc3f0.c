/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0A:0x801dc3f0.
 * Evidence: initialization helper, byte state increment, literal table
 * pointer 0x801e1dcc, and direct selector call. */
#include "mm8_fresh_untouched_types.h"

extern void FUN_80109080(int object);

void FUN_801dc3f0(int object)
{
    u8 state;

    FUN_80109080(object);
    *(u8 *)(object + 0x26) = 5;
    *(u8 *)(object + 0x25) = 0;
    *(u32 *)(object + 0x3c) = (u32)0x801e1dcc;
    *(u8 *)(object + 0x02) = 0;
    *(u8 *)(object + 0x03) = 0;
    *(u8 *)(object + 0x50) = 0;
    *(u8 *)(object + 0x52) = 0;
    *(u8 *)(object + 0x53) = 0;
    state = (u8)(*(u8 *)(object + 0x01) + 1);
    FUN_8010488c(object, 0);
    *(u8 *)(object + 0x01) = state;
}

