/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE08:0x801d8558.
 * Evidence: lifecycle branch, resolved local state helpers, and
 * verified object visibility helper FUN_80104a68. */
#include "mm8_fresh_untouched_types.h"

extern void FUN_801d85ac(void);
extern void FUN_801d8798(int object);

void FUN_801d8558(int object)
{
    if (*(u8 *)(object + 0x01) == 0) {
        FUN_801d85ac();
    } else {
        FUN_801d8798(object);
    }
    FUN_80104a68(object);
}

