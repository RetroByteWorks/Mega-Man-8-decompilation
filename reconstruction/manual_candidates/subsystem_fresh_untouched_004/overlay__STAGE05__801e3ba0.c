/* Assembly-guided manual reconstruction. Identity: overlay:STAGE05:0x801e3ba0. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e3ba0(int object)
{
    if ((*(u8 *)(object + 7) & 0x80) != 0)
        FUN_801e3e94();
    else
        FUN_801e3c14(object);
    FUN_80104a68(object);
    if ((FUN_801047c8(object) & 0xff) == 0)
        FUN_801058bc(object);
}
