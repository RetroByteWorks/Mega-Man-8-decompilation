/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801f3854.
 * Evidence: repeated lifecycle branch and verified animation advance. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801f38a8(void);
extern void FUN_801f3968(int object);

void FUN_801f3854(int object)
{
    if (*(u8 *)(object + 0x03) == 0) {
        FUN_801f38a8();
    } else {
        FUN_801f3968(object);
    }
    FUN_801049c0(object);
}

