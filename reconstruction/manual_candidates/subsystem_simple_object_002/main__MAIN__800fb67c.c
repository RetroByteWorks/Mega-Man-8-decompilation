/* Assembly-guided manual reconstruction; decode a packed object orientation. */
#include "mm8_simple_object_002_types.h"

void FUN_800fb67c(MM8PackedOrientationRecord *object, u16 packed)
{
    u8 value;

    value = (u8)packed;
    if ((packed & 0xff00) == 0) {
        value = (u8)(value - 0x41);
        object->orientation_0c = (u8)((value & 0x1f) << 3);
        object->orientation_0d = (u8)((value & 0xe0) >> 2);
    } else {
        object->orientation_0c = (u8)((value & 0x0f) << 4);
        object->orientation_0d = (u8)((value & 0xf0) + 0x20);
    }
}
