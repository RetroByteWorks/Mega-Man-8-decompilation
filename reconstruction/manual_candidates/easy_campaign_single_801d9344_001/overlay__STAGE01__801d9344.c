/* Assembly-guided manual reconstruction; dispatch-wrapper sibling. */
/* Identity: overlay:STAGE01:801d9344. */
#include "mm8_easy_campaign_single_801d9344_001_types.h"

void FUN_801d9344(u8 *object)
{
    PTR_FUN_801e6710[object[2]]();
    if (object[2] != 3u) {
        FUN_80104c34(object);
        FUN_801049c0(object);
    }
}
