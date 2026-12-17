/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0B:801e694c; family F0340.
 * This is the overlay-local sibling of STAGE03:801e6ebc. */
#include "mm8_easy_campaign_family_0462_0340_001_types.h"

void FUN_801e694c(int *object)
{
    u8 index;
    u8 mask;

    do {
        index = (u8)(FUN_80104d68() & 3);
        mask = DAT_80139548[index];
    } while ((DAT_801b29a0 & mask) != 0);
    *(u8 *)((char *)object + 0x4a) = index;
}
