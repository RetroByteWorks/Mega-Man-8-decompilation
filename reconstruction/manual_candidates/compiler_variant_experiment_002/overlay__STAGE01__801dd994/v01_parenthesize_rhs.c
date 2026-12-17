/* Assembly-guided manual reconstruction; verified-family expansion 001. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"

extern int FUN_8010488c();
extern int FUN_801dde20();

void FUN_801dd994(int param_1)
{
    if (*(char *)(param_1 + 2) == '\0') {
        FUN_8010488c(param_1, 0);
        *(char *)(param_1 + 2) = (*(char *)(param_1 + 2) + '\x01');
    } else if (FUN_801dde20(param_1) != 0) {
        *(char *)(param_1 + 1) = 2;
        *(char *)(param_1 + 2) = 0;
    }
    return;
}
