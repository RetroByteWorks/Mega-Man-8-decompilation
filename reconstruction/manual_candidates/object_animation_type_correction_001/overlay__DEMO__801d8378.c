/* Assembly-guided type correction; object-animation subsystem campaign 001. */
/* Identity: overlay:DEMO:801d8378. */
/* Previous source is preserved under subsystem_simple_object_007. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern u16 DAT_8017054c;
extern signed char DAT_801cf840;

void FUN_801d8378(int param_1)
{
    (*(code *)(&PTR_FUN_801dbc90)[*(byte *)(param_1 + 1)])(param_1, &DAT_8017054c);
    if ((DAT_801cf840 == 3) || (DAT_8017054c == 0x204))
        FUN_80105864(param_1);
}
