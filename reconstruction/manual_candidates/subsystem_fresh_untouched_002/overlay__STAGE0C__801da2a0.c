/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0C:0x801da2a0.
 * Evidence: successful F0217 sibling pattern; lifecycle branch and
 * confirmed FUN_80104a68(object) contract. */
#include "mm8_fresh_untouched_002_types.h"

extern void FUN_801da2f4(void);
extern void FUN_801da4e0(int object);

void FUN_801da2a0(int object)
{
    if (*(u8 *)(object + 0x01) == 0) {
        FUN_801da2f4();
    } else {
        FUN_801da4e0(object);
    }
    FUN_80104a68(object);
}

