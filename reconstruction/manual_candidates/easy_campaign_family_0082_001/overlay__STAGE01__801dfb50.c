/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:801dfb50; family F0082. */
#include "mm8_easy_campaign_family_0082_001_types.h"

void FUN_801dfb50(int *object)
{
    u8 counter;

    FUN_801e158c(object);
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
