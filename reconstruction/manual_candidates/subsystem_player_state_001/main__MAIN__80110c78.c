/* Assembly-guided manual reconstruction; player terminal-hit writer. */
#include "mm8_player_types.h"

void FUN_80110c78(MM8PlayerRecord *source)
{
    MM8PlayerRecord *target;

    if (source->guard_a1 != 0) return;
    if (DAT_801b2949 == 0) return;
    target = DAT_801b2980;
    if (target == 0) return;
    if (source->lifecycle_43 == 0) return;
    if ((source->input & 0x60u) == 0) return;
    if (FUN_801076cc(source, target) == 0) return;
    source->state = 3;
    source->action_8a = 1;
    source->transition = 0;
    target->state_54.byte = 6;
}
