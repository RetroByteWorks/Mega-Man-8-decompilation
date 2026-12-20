/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801dc174.
 * Evidence: lifecycle branch, resolved local state helpers, and
 * verified object visibility helper FUN_80104a68. */
#include "mm8_fresh_untouched_types.h"

extern void FUN_801dc1c8(void);
extern void FUN_801dc3b4(int object);

void FUN_801dc174(int object)
{
    if (*(u8 *)(object + 0x01) == 0) {
        FUN_801dc1c8();
    } else {
        FUN_801dc3b4(object);
    }
    FUN_80104a68(object);
}

