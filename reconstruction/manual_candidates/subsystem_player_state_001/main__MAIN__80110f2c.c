/* Assembly-guided manual reconstruction; input-driven acceleration clamp. */
#include "mm8_player_types.h"

void FUN_80110f2c(MM8PlayerRecord *record)
{
    if ((record->input & 0x8000u) != 0) {
        record->x_acceleration = -0x4000;
    } else if ((record->input & 0x2000u) != 0) {
        record->x_acceleration = 0x4000;
    } else if (record->x_velocity > 0) {
        record->x_acceleration = -0x4000;
    } else if (record->x_velocity < 0) {
        record->x_acceleration = 0x4000;
    } else {
        record->x_acceleration = 0;
    }

    if ((record->input & 0x1000u) != 0) {
        record->y_acceleration = -0x4000;
    } else if ((record->input & 0x4000u) != 0 || record->y_velocity > 0) {
        record->y_acceleration = 0x4000;
    } else if (record->y_velocity < 0) {
        record->y_acceleration = -0x4000;
    } else {
        record->y_acceleration = 0;
    }

    if (record->x_acceleration > 0 && record->x_velocity > 0x1ffff) {
        record->x_acceleration = 0;
    }
    if (record->x_acceleration < 0 && record->x_velocity < -0x1ffff) {
        record->x_acceleration = 0;
    }
    if (record->y_acceleration > 0 && record->y_velocity < -0x1ffff) {
        record->y_acceleration = 0;
    }
    if (record->y_acceleration < 0 && record->y_velocity > 0x1ffff) {
        record->y_acceleration = 0;
    }
    FUN_80104c58(record);
}
