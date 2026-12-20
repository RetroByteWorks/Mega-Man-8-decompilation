/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:0x801ded6c.
 * Evidence: signed +0x2e gate, resolved FUN_80104D68 result,
 * explicit animation mode 0x19, and byte state writes. */
#include "mm8_fresh_untouched_002_types.h"

extern int FUN_80104d68(void);

void FUN_801ded6c(int object)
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

