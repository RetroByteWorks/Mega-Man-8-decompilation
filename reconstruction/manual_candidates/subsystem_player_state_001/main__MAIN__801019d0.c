/* Assembly-guided manual reconstruction; player input normalization pilot 001. */
#include "mm8_player_types.h"

void FUN_801019d0(void)
{
    u16 input;
    u16 current;
    u16 previous;

    input = DAT_801b2954;
    current = input & 0xf000u;
    if ((input & DAT_801b28ec) != 0) current |= 0x80u;
    if ((input & DAT_801b28ee) != 0) current |= 0x10u;
    if ((input & DAT_801b28f0) != 0) current |= 0x40u;
    if ((input & DAT_801b28f2) != 0) current |= 0x20u;
    if ((input & DAT_801b28f4) != 0) current |= 0x04u;
    if ((input & DAT_801b28f6) != 0) current |= 0x08u;
    if ((input & DAT_801b28f8) != 0) current |= 0x800u;

    previous = DAT_8015e294;
    DAT_8015e294 = current;
    DAT_8015e296 = previous;
    DAT_8015e298 = (current ^ previous) & current;
}
