/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801ee688.
 * Evidence: repeated F0640 input normalization and direct
 * FUN_8010488c(object, mode) contract. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801ee688(int object, int input)
{
    int high;
    int nibble;
    int mode;

    high = (((input & 0x80) ^ 0x80) >> 1) |
           ((input + 0x40) & 0xffffff80);
    *(u8 *)(object + 0x25) = (u8)high;
    input &= 0xff;
    if (((input + 0x40) & 0x40) != 0) {
        nibble = (input >> 4) & 3;
        mode = 4 - nibble;
    } else {
        mode = (input >> 4) & 3;
    }
    FUN_8010488c(object, (mode + 0x2c) & 0xff);
}

