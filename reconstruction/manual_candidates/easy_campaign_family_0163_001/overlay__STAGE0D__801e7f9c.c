/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:801e7f9c; family F0163. */
#include "mm8_easy_campaign_family_0163_001_types.h"

void FUN_801e7f9c(int *object)
{
    int spawned;

    if (*(s16 *)((char *)object + 0x2e) < 0) {
        spawned = FUN_801ea520(*(s16 *)((char *)object + 0xe),
                              *(s16 *)((char *)object + 0x12), 0xe, 7);
        if (spawned != 0)
            *(u8 *)(spawned + 0x25) = *(u8 *)((char *)object + 0x25);
        *(u8 *)((char *)object + 2) = 0;
        *(u8 *)((char *)object + 3) = 0;
        *(u8 *)((char *)object + 4) = 0;
    }
}
