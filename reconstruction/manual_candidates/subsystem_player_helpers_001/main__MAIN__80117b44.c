/* Assembly-guided manual reconstruction; player collision-state predicate. */
#include "mm8_player_types_003.h"

int FUN_80117b44(MM8PlayerRecord *record)
{
    if (record->y.halves.integer < (s16) (DAT_801b2988 + 8)) {
        if (FUN_80107204((int) record->x.halves.integer,
                         (int) record->y.halves.integer - 8) == 2) {
            return 1;
        }
        return 0;
    }
    return 1;
}
