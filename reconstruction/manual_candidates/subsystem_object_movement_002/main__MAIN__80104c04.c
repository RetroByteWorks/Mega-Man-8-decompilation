/* Assembly-guided manual reconstruction; reset animation registration counts. */
#include "mm8_object_pool_types.h"

void FUN_80104c04(void)
{
    u32 index;

    index = 0;
    while (index < 0x0d)
        DAT_8015c978[index++] = 0;
}
