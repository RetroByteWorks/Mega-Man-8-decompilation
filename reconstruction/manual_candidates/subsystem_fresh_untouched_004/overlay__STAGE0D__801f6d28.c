/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0D:0x801f6d28. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801f6d28(int object)
{
    if (*(u8 *)(object + 1) == 0) {
        *(u8 *)(object + 1) = 1;
        *(u8 *)(object + 0x27) = 0x34;
        *(u16 *)(object + 0x2c) = DAT_801703b0;
        *(u8 *)(object + 0x25) = 0;
        *(u8 *)(object + 0x26) = 0;
        *(u8 *)(object + 0x24) = DAT_801629f1;
        FUN_8010488c(object, 0);
        FUN_80104a68(object);
    }
    FUN_801049c0(object);
    if (*(s16 *)(object + 0x2e) < 0)
        FUN_80105864(object);
    else
        FUN_80104a68(object);
}
