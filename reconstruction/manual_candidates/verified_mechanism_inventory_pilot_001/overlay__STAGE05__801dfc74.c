/* Assembly-guided manual reconstruction; byte decrement and wrap. */
#include "mm8_verified_mechanism_pilot_001_types.h"

void FUN_801dfc74(int param_1, int param_2)
{
    u8 value;

    if (param_2 == 0) {
        return;
    }
    value = *(u8 *)(param_1 + 0x59);
    if (param_2 < 1) {
        value = value + 1;
        *(u8 *)(param_1 + 0x59) = value;
        if (value == 0x78) {
            *(u8 *)(param_1 + 0x59) = 0;
        }
    } else {
        value = value - 1;
        *(u8 *)(param_1 + 0x59) = value;
        if (value == 0xff) {
            *(u8 *)(param_1 + 0x59) = 0x77;
        }
    }
}
