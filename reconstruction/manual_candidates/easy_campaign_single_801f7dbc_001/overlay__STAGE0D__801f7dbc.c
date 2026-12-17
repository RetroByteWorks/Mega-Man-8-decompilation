/* Assembly-guided manual reconstruction; verified movement-helper family. */
/* Identity: overlay:STAGE0D:801f7dbc. */
#include "mm8_easy_campaign_single_801f7dbc_001_types.h"

void FUN_801f7dbc(int object)
{
    int partner;

    partner = *(int *)(object + 0x1c);
    FUN_80104c34();
    if (*(s16 *)(partner + 0x12) <= *(s16 *)(object + 0x12)) {
        *(u32 *)(object + 0x10) = *(u32 *)(partner + 0x10);
        *(u8 *)(partner + 0x45) = 2u;
        *(u8 *)(object + 2) = 2u;
    }
}
