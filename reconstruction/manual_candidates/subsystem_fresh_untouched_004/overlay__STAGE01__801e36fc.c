/* Assembly-guided manual reconstruction. Identity: overlay:STAGE01:0x801e36fc. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e36fc(int object)
{
    int ready;

    if (*(u8 *)(object + 1) != 0) {
        FUN_801e3830();
    } else {
        FUN_801e3774(object);
    }
    ready = FUN_801047c8(object);
    if ((ready & 0xff) == 0)
        FUN_801058bc(object);
    else
        FUN_80104a68(object);
}
