/* Assembly-guided manual reconstruction; falling/contact state helper. */
#include "mm8_player_types.h"

int FUN_8010f33c(MM8PlayerRecord *record)
{
    record->y_acceleration = record->state_54.word;
    if (record->mode_7c == 0) {
        FUN_80110810(record);
    }
    FUN_8010f300(record);
    FUN_80104c58(record);
    if ((record->input & 0x60u) == 0) {
        record->y_velocity = -1;
    }
    if (record->y_velocity < 0 || (record->motion_flags & 0x40u) != 0) {
        record->y_velocity = 0;
        return 0;
    }
    return 1;
}
