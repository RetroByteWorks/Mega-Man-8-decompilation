/* Assembly-guided manual reconstruction; action-state transition helper. */
#include "mm8_player_types.h"

void FUN_8010ca04(MM8PlayerRecord *record)
{
    if ((record->input & 0x1000u) != 0) {
        FUN_801048dc(record, 0xe, record->animation_subtimer);
        record->transition = 1;
        FUN_8010c930(record);
        return;
    }
    if ((record->input & 0x4000u) != 0) {
        record->y_velocity = -0x14000;
        FUN_80104c34(record);
        FUN_801049c0(record);
        if (DAT_801c3351 != 0) {
            FUN_80104c34(record);
            FUN_801049c0(record);
        }
    }
    if ((record->motion_flags & 0x80u) != 0) {
        record->state = 0;
        record->transition = 0;
        record->lifecycle_43 = 0;
        record->cleanup_78 = 0;
    }
}
