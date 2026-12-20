/* Assembly-guided manual reconstruction; recovered state-table entry 4. */
#include "mm8_player_types.h"

void FUN_8010c698(MM8PlayerRecord *record)
{
    int continuing;

    if (record->transition == 0) {
        record->transition = 1;
        record->lifecycle_43 = 1;
        FUN_80110344(record, 6);
    }
    continuing = FUN_8010f3d0(record);
    if (continuing == 0) {
        record->transition = 0;
        if ((record->input & 0xa000u) != 0) {
            record->state = 2;
        } else {
            record->state = 5;
            record->state_95 = 5;
        }
    }
    FUN_80110398(record, 6);
    FUN_8010f634(record);
    FUN_8010f570(record);
    FUN_80110b3c(record);
    FUN_80110c78(record);
}
