/* Assembly-guided manual reconstruction; animation/object registration. */
#include "mm8_object_types.h"

void FUN_80104b84(MM8Object *object)
{
    u8 index;
    u8 count;

    index = object->animation_selector;
    if (index == 0xff)
        index = 0x0c;
    count = (u8)DAT_8015c978[index];
    if ((s8)count < DAT_8013845c[index]) {
        DAT_8015c978[index] = (s8)(count + 1);
        DAT_80138428[index][(s8)count] = (u32)object;
    }
}
