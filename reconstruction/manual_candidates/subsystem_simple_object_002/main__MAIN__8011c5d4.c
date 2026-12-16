/* Assembly-guided manual reconstruction; load four stage coordinates. */
#include "mm8_simple_object_002_types.h"

void FUN_8011c5d4(u16 index)
{
    u32 offset;

    offset = ((u32)(s16)index) << 3;
    DAT_801d2917 = 0;
    DAT_801d2926 = *(u16 *)(DAT_8013e020 + offset);
    DAT_801d2928 = *(u16 *)(DAT_8013e020 + offset + 2);
    DAT_801d292a = *(u16 *)(DAT_8013e020 + offset + 4);
    DAT_801d292c = *(u16 *)(DAT_8013e020 + offset + 6);
}
