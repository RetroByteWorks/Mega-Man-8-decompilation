/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE02:801deae8; family F0163. */
#include "mm8_easy_campaign_family_0163_001_types.h"

void FUN_801deae8(int *object)
{
    int spawned;

    if (*(s16 *)((char *)object + 0x2e) < 0) {
        spawned = FUN_801e106c(*(s16 *)((char *)object + 0xe),
                              *(s16 *)((char *)object + 0x12), 0xe, 7);
        if (spawned != 0)
            *(u8 *)(spawned + 0x25) = *(u8 *)((char *)object + 0x25);
        *(u8 *)((char *)object + 2) = 0;
        *(u8 *)((char *)object + 3) = 0;
        *(u8 *)((char *)object + 4) = 0;
    }
}
