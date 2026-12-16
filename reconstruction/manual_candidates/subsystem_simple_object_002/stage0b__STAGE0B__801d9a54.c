/* Assembly-guided manual reconstruction; test the alternate timing window. */
#include "mm8_simple_object_002_types.h"

u32 FUN_801d9a54(MM8StageObject *object)
{
    s32 elapsed;
    s16 lower;
    s16 upper;
    u32 slot;

    elapsed = (s16)(DAT_8015e24a - object->word_0e);
    slot = object->selector_07 & 0x0f;
    lower = *(s16 *)(DAT_801e82dc + (slot << 2));
    upper = *(s16 *)(DAT_801e82dc + (slot << 2) + 2);
    if (lower < elapsed)
        return 0;
    return (elapsed < upper) ? 0 : 1;
}
