/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE01:0x801e06a4.
 * Evidence: unsigned threshold comparison on +0x5c, explicit
 * animation mode 8, timer/effect updates, and resolved fields. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801e06a4(int object)
{
    u8 value;
    u8 limit;

    value = *(u8 *)(object + 0x5c);
    limit = DAT_801b29a1;
    if (limit < value && limit != 0xff) {
        return;
    }
    *(u8 *)(object + 0x51) = 5;
    value = *(u8 *)(object + 0x5d);
    FUN_8010488c(object, 8);
    *(u8 *)(object + 0x52) = value;
    FUN_8010544c(object, 0xc2);
    *(u8 *)(object + 0x03) = 4;
}

