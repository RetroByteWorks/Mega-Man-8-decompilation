/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE09:801dabd8.
 * Evidence: 25-instruction gated byte-state transition with a signed global
 * gate, reviewed object offsets, and one resolved helper call. */
#include "mm8_easy_campaign_single_801dabd8_001_types.h"

void FUN_801dabd8(int *object)
{
    u8 counter;

    FUN_801daf5c(object);
    if (DAT_801c73e8 == 0) {
        counter = *(u8 *)((char *)object + 0x59);
        *(u8 *)((char *)object + 3) = 0;
        *(u8 *)((char *)object + 4) = 0;
        counter = counter + 1;
        *(u8 *)((char *)object + 0x59) = counter;
        *(u8 *)((char *)object + 2) =
            *(u8 *)((char *)object + 2) + 1;
        FUN_801037e0(object, counter);
    }
}
