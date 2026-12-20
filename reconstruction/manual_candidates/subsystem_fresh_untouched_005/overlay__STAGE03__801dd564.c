/* Assembly-guided manual reconstruction. Identity: overlay:STAGE03:0x801dd564. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801dd564(int object)
{
    u32 related;
    if (*(u8 *)(object + 2) == 0)
        FUN_801dd60c(object);
    else
        FUN_801dd838(object);
    FUN_801ddb0c(object);
    if (*(u8 *)(object + 0x57) == 3) {
        related = *(u32 *)(object + 0x4c);
        if (*(u8 *)(object + 0x56) == 0 &&
            FUN_801ddbd0(object, related) != 0)
            *(u8 *)(related + 0x57) = 3;
        FUN_80105864(object);
    } else
        FUN_801072a0(object);
}
