/* Assembly-guided manual reconstruction; verified-family expansion 001. */
#include "../subsystem_simple_object_006/mm8_engine_routine_types.h"

extern int FUN_8010488c();
extern unsigned char DAT_801b29a6;

void FUN_801da538(int param_1)
{
    if (*(char *)(param_1 + 2) == '\0') {
        FUN_8010488c(param_1, 0);
        *(char *)(param_1 + 2) = *(char *)(param_1 + 2) + '\x01';
    }
    if ((DAT_801b29a6 & 1) != 0) {
        *(char *)(param_1 + 0x50) = 0;
        *(char *)(param_1 + 0x52) = 1;
        *(char *)(param_1 + 1) = 1;
        *(char *)(param_1 + 2) = 0;
    }
    return;
}
