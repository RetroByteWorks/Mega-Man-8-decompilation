/* Assembly-guided manual reconstruction; player/object motion state helper. */
#include "mm8_player_types.h"

void FUN_8010e8f8(MM8PlayerRecord *record)
{
    FUN_8010e7f8();
    record->y_acceleration = record->state_54.word;
    FUN_80104c58(record);
    if (record->y_velocity < record->y_floor) {
        record->y_velocity = record->y_floor;
    }
}
