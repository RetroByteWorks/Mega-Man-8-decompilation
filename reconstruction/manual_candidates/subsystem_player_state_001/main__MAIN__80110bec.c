/* Assembly-guided manual reconstruction; player interaction-state writer. */
#include "mm8_player_types.h"

void FUN_80110bec(MM8PlayerRecord *source)
{
    MM8PlayerRecord *target;
    u8 state;

    if (DAT_801b2949 == 0) return;
    target = DAT_801b2980;
    if (target == 0) return;
    if (FUN_801076cc(source, target) == 0) return;
    if (source->lifecycle_43 == 0) {
        state = 3;
        if (source->x_velocity < 0) state = 3;
        else if (source->x_velocity > 0) state = 2;
    } else {
        state = 1;
    }
    target->state_54.byte = state;
}
