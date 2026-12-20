/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0D:0x801e608c. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801e608c(int object)
{
    if (*(u8 *)(object + 0x51) == 0)
        FUN_801e6dcc(*(s16 *)(object + 0xe), *(s16 *)(object + 0x12),
                     0x1b, *(u8 *)(object + 0x26));
    else {
        FUN_801e6dcc(*(s16 *)(object + 0xe), *(s16 *)(object + 0x12),
                     0x1c, *(u8 *)(object + 0x26));
        FUN_8010544c(object, 0x159);
    }
    FUN_80105864(object);
}
