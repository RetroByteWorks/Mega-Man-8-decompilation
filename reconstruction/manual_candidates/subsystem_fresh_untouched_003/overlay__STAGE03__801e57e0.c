/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801e57e0.
 * Evidence: verified animation advance/selector contracts and
 * signed +0x2e transition branch. */
#include "mm8_fresh_untouched_003_types.h"

void FUN_801e57e0(int object)
{
    FUN_801049c0(object);
    if (*(s16 *)(object + 0x2e) < 0) {
        *(u8 *)(object + 0x02) = 3;
        FUN_8010488c(object, 2);
    } else if (*(u8 *)(object + 0x32) != 1) {
        FUN_8010544c(object, 0x37);
    }
}

