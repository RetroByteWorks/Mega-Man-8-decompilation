/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE04:0x801e4044.
 * Evidence: lifecycle branch followed by verified animation advance. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801e4094(int object);
extern void FUN_801e420c(int object);

void FUN_801e4044(int object)
{
    FUN_801049c0(object);
    if (*(u8 *)(object + 0x02) == 0) {
        FUN_801e4094(object);
    } else {
        FUN_801e420c(object);
    }
}

