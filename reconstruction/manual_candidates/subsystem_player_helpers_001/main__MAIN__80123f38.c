/* Assembly-guided manual reconstruction; player landing/collision transition helper. */
#include "mm8_player_types_003.h"

void FUN_80123f38(MM8PlayerRecord *record)
{
    s16 x;

    x = record->x.halves.integer;
    if (record->orientation != 0) {
        x = (s16) (x + 0x18);
    } else {
        x = (s16) (x - 0x18);
    }
    if (FUN_80107204((int) x,
                     (int) record->y.halves.integer + 0x28) == 0) {
        record->state = 4;
        record->y_velocity = 0;
        record->x_velocity = 0;
        record->physics_flags = 0;
        record->transition = 0;
    }
}
