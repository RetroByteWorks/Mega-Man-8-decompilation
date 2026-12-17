/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:801e2308; family F0406. */
#include "mm8_easy_campaign_family_0406_001_types.h"

void FUN_801e2308(int x, int y, int kind)
{
    int object;

    object = FUN_80105770(x, y, kind);
    if (object != 0) {
        *(u8 *)(object + 0) = 1;
        *(u8 *)(object + 6) = 0x28;
        *(u8 *)(object + 7) = (u8)kind;
        *(u16 *)(object + 0xe) = (u16)x;
        *(u16 *)(object + 0x12) = (u16)y;
    }
}
