/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:801e7e2c.
 * Evidence: direct byte selector dispatch followed by a byte countdown and
 * explicit zero-to-one reset. */
#include "easy_campaign_single_801e7e2c_001__mm8_easy_campaign_single_801e7e2c_001_types.h"

void FUN_801e7e2c(int *object)
{
    u8 countdown;

    PTR_FUN_801e9fb0[*(u8 *)((char *)object + 3)](object);
    countdown = (*(u8 *)((char *)object + 0x44) - 1);
    *(u8 *)((char *)object + 0x44) = countdown;
    if (countdown == 0)
        *(u8 *)((char *)object + 0x44) = 1;
}
