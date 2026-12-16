/* Assembly-guided manual reconstruction; read one indexed stage tile value. */
#include "mm8_simple_object_002_types.h"

u16 FUN_8010724c(u16 row, u16 column)
{
    u32 table_index;
    u32 page;
    u16 tile;

    page = ((u32)(s8)(row >> 8) + ((column & 0x1f00) >> 3));
    tile = DAT_8016ef34[page];
    table_index = (((u32)(row & 0xf0) >> 4) + (column & 0xf0));
    return ((u16 *)DAT_80171c3c + (tile << 8))[table_index];
}
