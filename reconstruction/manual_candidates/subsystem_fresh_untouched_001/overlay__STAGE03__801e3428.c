/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801e3428.
 * Evidence: countdown byte +0x50, direct FUN_8010488c(object, 0), and
 * verified animation helper contract. */
#include "mm8_fresh_untouched_types.h"

extern void FUN_801e3794(void);

void FUN_801e3428(int object)
{
    FUN_801e3794();
    *(u8 *)(object + 0x50) = (u8)(*(u8 *)(object + 0x50) - 1);
    if (*(u8 *)(object + 0x50) == 0) {
        FUN_8010544c(object, 0xac);
        *(u8 *)(object + 0x02) = 0;
        *(u8 *)(object + 0x03) = 0;
        FUN_8010488c(object, 0);
        *(u8 *)(object + 0x04) = 0;
    }
}

