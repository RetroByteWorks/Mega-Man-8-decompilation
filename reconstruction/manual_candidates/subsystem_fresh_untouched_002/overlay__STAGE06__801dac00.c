/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE06:0x801dac00.
 * Evidence: successful F0217 sibling pattern; lifecycle branch and
 * confirmed FUN_80104a68(object) contract. */
#include "mm8_fresh_untouched_002_types.h"

extern void FUN_801dac54(void);
extern void FUN_801dae40(int object);

void FUN_801dac00(int object)
{
    if (*(u8 *)(object + 0x01) == 0) {
        FUN_801dac54();
    } else {
        FUN_801dae40(object);
    }
    FUN_80104a68(object);
}

