/* Assembly-guided manual reconstruction. Identity: overlay:STAGE05:0x801e8a00. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e8a00(int object)
{
    int ready;

    FUN_80104c58(object);
    ready = FUN_801047c8(object);
    if (ready == 0) {
        FUN_80105864(object);
    } else if (*(u8 *)(object + 0x38) == 0 ||
               (DAT_80170574 & 1) == 0) {
        FUN_80104a68(object);
    }
}
