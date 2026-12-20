/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801deb68.
 * Evidence: repeated F0302 animation wrapper; +0x50 countdown and
 * direct FUN_8010488c(object, 0). */
#include "mm8_fresh_untouched_types.h"

extern void FUN_801deed4(void);

void FUN_801deb68(int object)
{
    FUN_801deed4();
    *(u8 *)(object + 0x50) = (u8)(*(u8 *)(object + 0x50) - 1);
    if (*(u8 *)(object + 0x50) == 0) {
        FUN_8010544c(object, 0xac);
        *(u8 *)(object + 0x02) = 0;
        *(u8 *)(object + 0x03) = 0;
        FUN_8010488c(object, 0);
        *(u8 *)(object + 0x04) = 0;
    }
}

