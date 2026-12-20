/* Assembly-guided manual reconstruction; contact/recovery state helper. */
#include "mm8_player_types.h"

int FUN_8010f3d0(MM8PlayerRecord *record)
{
    record->y_acceleration = record->state_54.word;
    if (record->mode_7c == 0) {
        FUN_80110810(record);
    }
    FUN_8010f300(record);
    FUN_80104c58(record);
    if (record->y_velocity < record->y_floor) {
        record->y_velocity = record->y_floor;
    }
    if ((record->motion_flags & 0x80u) == 0) {
        return 1;
    }
    record->lifecycle_43 = 0;
    FUN_800fd100(2);
    return 0;
}
