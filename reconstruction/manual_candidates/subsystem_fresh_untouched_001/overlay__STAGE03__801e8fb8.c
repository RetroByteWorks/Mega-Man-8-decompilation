/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801e8fb8.
 * Evidence: direct FUN_801049c0(object), byte state/flag accesses, and
 * signed +0x2e comparison. */
#include "mm8_fresh_untouched_types.h"

void FUN_801e8fb8(int object)
{
    u8 value;

    FUN_801049c0(object);
    if (*(u8 *)(object + 0x07) == 0) {
        value = (u8)(*(u8 *)(object + 0x38) ^ 1);
        *(u8 *)(object + 0x38) = value;
    }
    if (*(s16 *)(object + 0x2e) < 0 &&
        *(u8 *)(object + 0x31) == 1) {
        *(u8 *)(object + 0x39) = 1;
    }
}

