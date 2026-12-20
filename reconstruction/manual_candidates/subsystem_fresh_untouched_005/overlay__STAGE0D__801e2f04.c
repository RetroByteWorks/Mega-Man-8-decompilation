/* Assembly-guided manual reconstruction. Identity: overlay:STAGE0D:0x801e2f04. */
#include "mm8_fresh_untouched_005_types.h"

void FUN_801e2f04(int object)
{
    int state;
    FUN_80104ccc(object);
    FUN_80106214(object);
    state = FUN_8010757c(object);
    if (state == 4) {
        FUN_801e342c(*(s16 *)(object + 0xe), *(s16 *)(object + 0x12));
        FUN_8010544c(object, 9);
        FUN_80105864(object);
    } else if ((*(u8 *)(object + 0x33) & 0x30) != 0) {
        *(u8 *)(object + 2) = 1;
        *(u8 *)(object + 3) = 0;
    } else if (FUN_801072a0(object) != 0) {
        *(u8 *)(object + 2) = 1;
        *(u8 *)(object + 3) = 0;
    } else if ((*(u8 *)(object + 0x33) & 0x80) != 0) {
        *(u32 *)(object + 0x18) = 0x20000;
        if (*(u8 *)(object + 3) == 0) {
            *(u8 *)(object + 0x50) = 2;
            *(u8 *)(object + 3) = 1;
        } else if ((u8)(*(u8 *)(object + 0x50) - 1) == 0) {
            *(u8 *)(object + 2) = 1;
            *(u8 *)(object + 3) = 0;
        }
    }
    FUN_801049c0(object);
    FUN_80104a68(object);
}
