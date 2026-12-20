/* Assembly-guided manual reconstruction correction; confirmed u8 collision-query return contract. */
#include "mm8_player_types_002.h"

void FUN_8010c930(MM8PlayerRecord *record)
{
    if ((record->input & 0x4000u) != 0) {
        FUN_801048dc(record, 0xf, record->animation_subtimer);
        record->transition = 2;
        FUN_8010ca04(record);
        return;
    }
    if ((record->input & 0x1000u) != 0) {
        record->y_velocity = 0x14000;
        FUN_80104c34(record);
        FUN_801049c0(record);
        if (DAT_801c3351 != 0) {
            FUN_80104c34(record);
            FUN_801049c0(record);
        }
        if (FUN_80107204((int)record->x.halves.integer,
                         (int)record->y.halves.integer - 10) == 0) {
            record->state = 9;
            record->transition = 0;
            record->y.halves.integer = (record->y.halves.integer & 0x1ff0) + 6;
        }
    }
}
