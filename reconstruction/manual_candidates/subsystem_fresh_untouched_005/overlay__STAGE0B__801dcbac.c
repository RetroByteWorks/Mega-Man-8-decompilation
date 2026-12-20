/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0B:0x801dcbac. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801dcbac(int object)
{
    u32 related;
    if (*(u8 *)(object + 2) == 0)
        FUN_801dcc54(object);
    else
        FUN_801dce80(object);
    FUN_801dd154(object);
    if (*(u8 *)(object + 0x57) == 3) {
        related = *(u32 *)(object + 0x4c);
        if (*(u8 *)(object + 0x56) == 0 &&
            FUN_801dd218(object, related) != 0)
            *(u8 *)(related + 0x57) = 3;
        FUN_80105864(object);
    } else
        FUN_801072a0(object);
}
