/* Assembly-guided manual reconstruction; add the selected stage delta. */
#include "mm8_simple_object_002_types.h"

void FUN_801e886c(MM8StageObject *object)
{
    u32 selector;
    u32 enabled;
    s32 delta;

    selector = (u32)object->state_44;
    enabled = (DAT_8015e27f != 0) ? 1 : 0;
    delta = *(s32 *)(DAT_801e9fe8 + (selector << 3) + (enabled << 2));
    *(s32 *)DAT_8015e248 += delta;
}
