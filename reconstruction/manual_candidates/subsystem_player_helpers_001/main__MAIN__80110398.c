/* Assembly-guided manual reconstruction; player animation timing helper. */
#include "mm8_player_types_003.h"

void FUN_80110398(MM8PlayerRecord *record, int animation)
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
    if (MM8_PLAYER_BYTE_68(record) != 0) {
        MM8_PLAYER_BYTE_6C(record) =
            (u8) (MM8_PLAYER_BYTE_6C(record) - 1);
        if (MM8_PLAYER_BYTE_6C(record) == 0) {
            FUN_801048dc(record, selected, record->animation_subtimer);
            MM8_PLAYER_BYTE_68(record) = 0;
        }
    }
    FUN_801049c0(record);
}
