/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0D:0x801dbb6c. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801dbb6c(int object)
{
    int ready;

    FUN_801049c0(object);
    if (*(u8 *)(object + 2) == 0)
        FUN_801dbc0c(object);
    else
        FUN_801dbe68(object);
    ready = FUN_801047c8(object);
    if (ready == 0)
        FUN_80105864(object);
    else if (*(u8 *)(object + 2) == 0 || (DAT_80170574 & 1) != 0)
        FUN_80104a68(object);
}
