/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0B:0x801dba9c. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801dba9c(int object)
{
    int ready;
    FUN_80108e84(object);
    if (*(u8 *)(object + 2) == 0) {
        FUN_8012a5fc(object, 0);
        FUN_801dbd84(object);
        FUN_80108fd8(object, 0);
    }
    ready = *(u8 *)(object + 7) & 0x80;
    if (ready != 0)
        FUN_80105864(object);
    else
        FUN_801058bc(object);
}
