/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE08:0x801db0fc.
 * Evidence: explicit state-to-animation selector mapping through
 * FUN_8010488c(object, mode). */
#include "mm8_fresh_untouched_types.h"

void FUN_801db0fc(int object, int mode)
{
    u8 state;

    state = *(u8 *)(object + 0x07);
    if (state == 0) {
        mode = 4;
    } else if (state == 1) {
        mode = 3;
    } else if (state == 2) {
        mode = 5;
        if (*(u8 *)(object + 0x52) != 0) {
            mode = 0x1a;
        }
    }
    FUN_8010488c(object, mode);
}

