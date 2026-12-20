/* Assembly-guided manual reconstruction. Identity: overlay:STAGE05:0x801e4174. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801e4174(int object)
{
    int ready;
    u8 flags;

    FUN_801e4200(object);
    ready = FUN_80104820(object, 0x38, 0x78);
    if ((ready & 0xff) == 0) {
        flags = *(u8 *)(object + 7);
        if ((flags & 0x80) != 0 &&
            ((DAT_801b29a2 >> flags) & 1) != 0)
            FUN_80104a68(object);
        else
            FUN_801058bc(object);
    } else {
        FUN_80104a68(object);
    }
}
