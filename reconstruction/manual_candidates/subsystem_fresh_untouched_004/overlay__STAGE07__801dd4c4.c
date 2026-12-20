/* Assembly-guided manual reconstruction. Identity: overlay:STAGE07:0x801dd4c4. */
#include "mm8_fresh_untouched_004_types.h"

void FUN_801dd4c4(int object)
{
    u32 related;

    related = *(u32 *)(object + 0x4c);
    if (*(u8 *)(related + 0) == 0 || *(u8 *)(related + 6) != 0x56) {
        FUN_80105864(object);
    } else if (*(u8 *)(object + 2) == 0) {
        FUN_801dd560(object);
    } else {
        FUN_801dd5b4(object);
    }
    if (*(u8 *)(object + 0x51) == 0)
        FUN_80104a68(object);
}
