/* Assembly-guided manual reconstruction; initialize four resident slots. */
#include "mm8_simple_object_002_types.h"

extern void FUN_800f7f58(u32 slot);

void FUN_800f7fc4(void)
{
    u32 slot;

    slot = 0;
    while (slot < 4) {
        FUN_800f7f58(slot);
        slot += 1;
    }
}
