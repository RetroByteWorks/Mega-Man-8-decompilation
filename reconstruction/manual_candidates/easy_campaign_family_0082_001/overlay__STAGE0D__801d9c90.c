/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:801d9c90; family F0082. */
#include "mm8_easy_campaign_family_0082_001_types.h"

void FUN_801d9c90(int *object)
{
    u8 counter;

    FUN_801db6cc(object);
    if (*(u8 *)((char *)object + 0x56) == 2) {
        *(u8 *)((char *)object + 2) = 4;
    } else {
        counter = *(u8 *)((char *)object + 0x50) - 1;
        *(u8 *)((char *)object + 0x50) = counter;
        if (counter == 0) {
            *(u8 *)((char *)object + 2) = 0;
            *(u8 *)((char *)object + 3) = 0;
            *(u8 *)((char *)object + 4) = 0;
        }
    }
}
