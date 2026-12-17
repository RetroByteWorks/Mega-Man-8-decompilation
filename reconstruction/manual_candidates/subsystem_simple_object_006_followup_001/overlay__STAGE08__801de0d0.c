/* Assembly-guided manual correction; F0187 threshold is -0x5c000 per target comparison. */
#include "../subsystem_simple_object_006/mm8_engine_routine_types.h"
extern int FUN_80104c34();
extern int FUN_80104ccc();

void FUN_801de0d0(int param_1)
{
    if (*(int *)(param_1 + 0x18) < -0x5c000) {
        *(u32 *)(param_1 + 0x18) = 0xfffa0000;
        FUN_80104c34();
    } else {
        FUN_80104ccc();
    }
    return;
}
