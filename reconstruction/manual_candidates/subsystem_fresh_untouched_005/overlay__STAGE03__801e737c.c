/* Assembly-guided manual reconstruction. Identity: overlay:STAGE03:0x801e737c. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801e737c(int object)
{
    u32 child;
    int ready;
    ready = FUN_801e7520(object);
    if (ready == 0) {
        FUN_80105864(object);
        return;
    }
    FUN_801049c0(object);
    if (*(u8 *)(object + 2) != 0) {
        if (*(s16 *)(object + 0x2e) < 0) {
            *(u8 *)(object + 2) = 0;
            *(u8 *)(object + 0x48) = 0x3c;
            FUN_8010488c(object, 2);
        }
    } else if (*(u8 *)(object + 0x48) != 0) {
        *(u8 *)(object + 0x48) = (u8)(*(u8 *)(object + 0x48) - 1);
    } else if ((*(u16 *)(0x8015e294) & 0x90) != 0) {
        child = FUN_80105628();
        if (child != 0) {
            *(u8 *)(child + 0) = 1;
            *(u8 *)(child + 6) = 7;
            *(u8 *)(child + 7) = 0;
            *(s16 *)(child + 0xe) = (s16)(*(u16 *)(object + 0xe) + 0x1f);
            *(s16 *)(child + 0x12) = (s16)(*(u16 *)(object + 0x12) - 0x14);
            *(u8 *)(object + 2) = 1;
            FUN_8010488c(object, 3);
        }
    }
    FUN_80104a68(object);
}
