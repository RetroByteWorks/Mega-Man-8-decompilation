/* Assembly-guided manual reconstruction; player input/state transition helper. */
#include "mm8_player_types_003.h"

void FUN_80110b3c(MM8PlayerRecord *record)
{
    u16 y_integer;

    if (record->guard_a1 == 0 && MM8_PLAYER_BYTE_72(record) != 0 &&
        (record->input & 0x1000u) != 0) {
        if (MM8_PLAYER_BYTE_68(record) != 0) {
            record->state = 0xb;
            FUN_8010488c(record, 0x24);
        } else {
            record->state = 6;
        }
        y_integer = MM8_PLAYER_U16_AT(record, 0x34);
        record->x.halves.integer = (s16) y_integer;
        record->transition = 0;
        record->cleanup_78 = 1;
        y_integer = MM8_PLAYER_U16_AT(record, 0x36);
        record->y.halves.integer = (s16) y_integer;
        record->x.halves.integer =
            (s16) ((MM8_PLAYER_U16_AT(record, 0x0e) & 0x1ff0) + 8);
    }
}
