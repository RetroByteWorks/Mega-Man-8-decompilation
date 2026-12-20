/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801f3af8.
 * Evidence: repeated lifecycle branch and verified animation advance. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801f3b4c(void);
extern void FUN_801f3bcc(int object);

void FUN_801f3af8(int object)
{
    if (*(u8 *)(object + 0x03) == 0) {
        FUN_801f3b4c();
    } else {
        FUN_801f3bcc(object);
    }
    FUN_801049c0(object);
}

