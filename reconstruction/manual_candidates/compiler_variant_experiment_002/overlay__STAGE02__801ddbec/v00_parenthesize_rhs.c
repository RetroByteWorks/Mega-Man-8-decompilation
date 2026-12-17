/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE02:801ddbec.
 * Evidence: fixed object initialization followed by direct masked selector
 * dispatch and a known final helper. */
#include "easy_campaign_single_801ddbec_001__mm8_easy_campaign_single_801ddbec_001_types.h"

void FUN_801ddbec(int *object)
{
    u8 selector;

    FUN_80109080(object);
    *(u8 *)((char *)object + 0x49) = 6;
    *(u32 *)((char *)object + 0x4c) = 0x80060000U;
    selector = (*(u8 *)((char *)object + 7) & 0x7f);
    PTR_FUN_801e87ec[selector](object);
    FUN_80103224(object);
}
