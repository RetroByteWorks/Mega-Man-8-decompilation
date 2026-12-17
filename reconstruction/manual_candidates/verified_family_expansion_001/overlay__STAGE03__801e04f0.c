/* Assembly-guided manual reconstruction; verified-family expansion 001. */
#include "../subsystem_simple_object_006/mm8_engine_routine_types.h"

extern int FUN_801049c0();
extern int FUN_80105864();
extern int FUN_801072a0();

void FUN_801e04f0(int param_1)
{
    FUN_801049c0();
    if (*(short *)(param_1 + 0x2e) < 0)
        FUN_80105864(param_1);
    else if (*(char *)(param_1 + 0x32) == '\0')
        FUN_801072a0(param_1);
    return;
}
