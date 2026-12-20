/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0A:0x801e0828. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e0828(int object)
{
    int ready;

    if (*(u8 *)(object + 1) != 0)
        FUN_801e095c();
    else
        FUN_801e08a0(object);
    ready = FUN_801047c8(object);
    if ((ready & 0xff) == 0)
        FUN_801058bc(object);
    else
        FUN_80104a68(object);
}
