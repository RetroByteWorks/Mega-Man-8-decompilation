/* Assembly-guided manual reconstruction. Identity: overlay:STAGE06:0x801de3e4. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801de3e4(int object)
{
    if (*(u8 *)(object + 0x51) == 0)
        FUN_801df124(*(s16 *)(object + 0xe), *(s16 *)(object + 0x12),
                     0x1b, *(u8 *)(object + 0x26));
    else {
        FUN_801df124(*(s16 *)(object + 0xe), *(s16 *)(object + 0x12),
                     0x1c, *(u8 *)(object + 0x26));
        FUN_8010544c(object, 0x159);
    }
    FUN_80105864(object);
}
