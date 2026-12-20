/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801e2ca0.
 * Evidence: repeated lifecycle branch and verified animation advance. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801e2cf0(int object);
extern void FUN_801e2e68(int object);

void FUN_801e2ca0(int object)
{
    FUN_801049c0(object);
    if (*(u8 *)(object + 0x02) == 0) {
        FUN_801e2cf0(object);
    } else {
        FUN_801e2e68(object);
    }
}

