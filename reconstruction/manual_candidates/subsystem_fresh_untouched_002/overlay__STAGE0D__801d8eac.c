/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801d8eac.
 * Evidence: repeated F0075 signed gate, global latch, and
 * explicit animation selection. */
#include "mm8_fresh_untouched_002_types.h"

extern int FUN_80104d68(void);

void FUN_801d8eac(int object)
{
    int state;

    if (*(s16 *)(object + 0x2e) >= 0) {
        return;
    }
    if (DAT_801cf53c != 0) {
        return;
    }
    state = (FUN_80104d68() & 1) + 5;
    *(u8 *)(object + 0x03) = (u8)state;
    *(u8 *)(object + 0x51) = 1;
    *(u8 *)(object + 0x52) = 0x33;
    FUN_8010488c(object, 0x19);
    *(u8 *)(object + 0x04) = 0;
}

