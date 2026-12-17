/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:801e6ebc; family F0340.
 * The loop mirrors the target's direct byte-table indexing and mask test. */
#include "mm8_easy_campaign_family_0462_0340_001_types.h"

void FUN_801e6ebc(int *object)
{
    u8 index;
    u8 mask;

    do {
        index = (u8)(FUN_80104d68() & 3);
        mask = DAT_80139548[index];
    } while ((DAT_801b29a0 & mask) != 0);
    *(u8 *)((char *)object + 0x4a) = index;
}
