/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE06:801dcd1c; family F0462.
 * The signed state test, helper calls, byte fields, and delay-slot writes
 * follow the independently reviewed target assembly. */
#include "mm8_easy_campaign_family_0462_0340_001_types.h"

void FUN_801dcd1c(int *object)
{
    u8 value;
    u8 nonzero;

    FUN_801049c0(object);
    if (*(s16 *)((char *)object + 0x2e) < 0) {
        FUN_8010910c(object);
        value = *(u8 *)((char *)object + 0x55);
        nonzero = *(u8 *)((char *)object + 0x55);
        *(u8 *)((char *)object + 3) = 0;
        *(u8 *)((char *)object + 4) = 0;
        *(u8 *)((char *)object + 2) = value;
        if (nonzero != 0)
            *(u8 *)((char *)object + 0x56) = *(u8 *)((char *)object + 0x55);
    }
}
