/* Assembly-guided manual reconstruction; player animation selection helper. */
#include "mm8_player_types_003.h"

void FUN_80110344(MM8PlayerRecord *record, int animation)
{
    u8 selected;

    selected = (u8) animation;
    if (MM8_PLAYER_BYTE_77(record) != 0) {
        if (selected == 8) {
            selected = 2;
        } else {
            selected = 0x22;
        }
    }
    MM8_PLAYER_BYTE_69(record) = selected;
    if (MM8_PLAYER_BYTE_68(record) != 0) {
        selected = (u8) (selected + 1);
    }
    FUN_8010488c(record, selected);
}
