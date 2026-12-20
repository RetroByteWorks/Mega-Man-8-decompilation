/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE05:0x801e1f28.
 * Evidence: countdown +0x50, explicit selector/effect calls, and
 * resolved four-argument local helper. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801e296c(int object, int a1, int a2, int a3);

void FUN_801e1f28(int object)
{
    u8 timer;

    timer = (u8)(*(u8 *)(object + 0x50) - 1);
    *(u8 *)(object + 0x50) = timer;
    if (timer != 0) {
        return;
    }
    FUN_8010488c(object, 8);
    *(u8 *)(object + 0x50) = 0x78;
    FUN_8010544c(object, 0x174);
    FUN_801e296c(object, 0, 0x1c, 1);
    *(u8 *)(object + 0x03) = 2;
    *(u8 *)(object + 0x04) = 0;
}

