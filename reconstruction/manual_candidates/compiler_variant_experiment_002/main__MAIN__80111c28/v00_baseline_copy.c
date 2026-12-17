/* Assembly-guided manual reconstruction; enter the resident mode state. */
#include "subsystem_simple_object_002__mm8_simple_object_002_types.h"

void FUN_80111c28(void)
{
    if (DAT_8015e283 != 0 && DAT_8015e2a3 != 0) {
        DAT_8015e2a3 = 0;
        DAT_8015e23e = 4;
        DAT_8015e23f = 0;
        DAT_8015e240 = 0;
        DAT_8015e2bb = 0;
        *(u32 *)DAT_8015e254 = 0;
        *(u32 *)DAT_8015e250 = 0;
    }
}
