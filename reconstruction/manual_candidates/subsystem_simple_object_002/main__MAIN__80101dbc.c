/* Assembly-guided manual reconstruction; clear the resident stage byte table. */
#include "mm8_simple_object_002_types.h"

void FUN_80101dbc(void)
{
    u32 offset;

    offset = 0;
    while (offset < 0x800) {
        DAT_801c54e8[offset] = 0;
        offset += 8;
    }
}
