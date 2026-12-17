/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE00:801d8b20.
 * Evidence: direct byte selector/table dispatch followed by the known setup
 * and record helper calls. */
#include "easy_campaign_single_801d8b20_001__mm8_easy_campaign_single_801d8b20_001_types.h"

void FUN_801d8b20(int *object)
{
    PTR_FUN_801e25ac[*(u8 *)((char *)object + 3)](object);
    FUN_801049c0(object);
    FUN_80107bf4(object, &DAT_8015e23c, 1);
}
