/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0D:0x801f347c. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801f347c(int object)
{
    u32 related;

    related = *(u32 *)(object + 0x4c);
    if (*(u8 *)(related + 0) == 0 || *(u8 *)(related + 6) != 0x56) {
        FUN_80105864(object);
    } else if (*(u8 *)(object + 2) == 0) {
        FUN_801f3518(object);
    } else {
        FUN_801f356c(object);
    }
    if (*(u8 *)(object + 0x51) == 0)
        FUN_80104a68(object);
}
