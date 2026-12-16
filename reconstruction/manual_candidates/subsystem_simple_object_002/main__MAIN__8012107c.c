/* Assembly-guided manual reconstruction; restore seven input mapping words. */
#include "mm8_simple_object_002_types.h"

void FUN_8012107c(void)
{
    u16 index;
    u16 *source;
    u16 *destination;

    DAT_801507e5 = DAT_8015b064;
    source = (u16 *)0x801b28ec;
    destination = (u16 *)DAT_801507e0 + 8;
    index = 0;
    while (index < 7) {
        destination[index] = source[index];
        index += 1;
    }
}
