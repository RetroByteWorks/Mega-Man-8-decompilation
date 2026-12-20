/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0C:0x801e3a80.
 * Evidence: referenced record +0x5c, copied words +0x0c/+0x10,
 * unsigned fixed-point halfword +0x12, and resolved FUN_80105864 call. */
#include "mm8_fresh_untouched_types.h"

void FUN_801e3a80(int object)
{
    u32 related;
    u16 position;

    related = *(u32 *)(object + 0x5c);
    *(u32 *)(object + 0x0c) = *(u32 *)(related + 0x0c);
    *(u32 *)(object + 0x10) = *(u32 *)(related + 0x10);
    position = (u16)(*(u16 *)(object + 0x12) + 0x14);
    *(u8 *)(object + 0x25) = *(u8 *)(related + 0x25);
    *(u16 *)(object + 0x12) = position;
    if (DAT_801b29a5 != 0) {
        DAT_801b29a5 = 0;
        FUN_80105864(object);
    }
}

