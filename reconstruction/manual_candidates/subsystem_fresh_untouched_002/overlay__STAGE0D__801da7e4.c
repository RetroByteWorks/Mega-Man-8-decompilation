/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0D:0x801da7e4.
 * Evidence: repeated F0092 threshold branch and explicit
 * FUN_8010488c(object, 8) contract. */
#include "mm8_fresh_untouched_002_types.h"

void FUN_801da7e4(int object)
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

