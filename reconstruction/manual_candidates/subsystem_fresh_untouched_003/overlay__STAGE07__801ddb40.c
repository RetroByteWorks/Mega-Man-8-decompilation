/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE07:0x801ddb40.
 * Evidence: repeated lifecycle branch and verified animation advance. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801ddb94(void);
extern void FUN_801ddc14(int object);

void FUN_801ddb40(int object)
{
    if (*(u8 *)(object + 0x03) == 0) {
        FUN_801ddb94();
    } else {
        FUN_801ddc14(object);
    }
    FUN_801049c0(object);
}

