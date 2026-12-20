/* Assembly-guided manual reconstruction. Identity: overlay:STAGE06:0x801dd95c. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801dd95c(int object)
{
    u32 related;
    u8 timer;

    related = *(u32 *)(object + 0x5c);
    *(u8 *)(object + 0x24) = *(u8 *)(related + 0x24);
    if (*(u8 *)(related + 1) == 5)
        *(u32 *)(object + 0x14) = 0;
    FUN_80104ccc(object);
    FUN_801049c0(object);
    FUN_80106214(object);
    timer = (u8)(*(u8 *)(object + 0x50) - 1);
    *(u8 *)(object + 0x50) = timer;
    if (timer == 0)
        FUN_80105864(object);
    else if (*(u8 *)(related + 0x30) == 0xf)
        FUN_80104a68(object);
}
