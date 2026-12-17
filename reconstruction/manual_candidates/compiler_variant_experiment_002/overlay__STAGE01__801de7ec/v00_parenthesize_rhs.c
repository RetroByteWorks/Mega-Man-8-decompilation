/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:801de7ec.
 * Evidence: direct object-byte selector dispatch, state preservation, and
 * two resolved post-dispatch helpers. */
#include "easy_campaign_single_801de7ec_001__mm8_easy_campaign_single_801de7ec_001_types.h"

void FUN_801de7ec(int *object)
{
    u8 previous;
    u8 selector;

    previous = (*(u8 *)((char *)object + 0x51));
    selector = *(u8 *)((char *)object + 2);
    *(u8 *)((char *)object + 0x51) = 0;
    *(u8 *)((char *)object + 0x53) = previous;
    PTR_FUN_801e6af4[selector](object);
    FUN_80103184(object);
    FUN_80104aec(object, 0x40);
}
