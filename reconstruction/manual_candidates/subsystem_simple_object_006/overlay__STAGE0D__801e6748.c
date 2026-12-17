/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_80105864();
extern int FUN_801e6dcc();
void FUN_801e6748(int param_1)

{
  FUN_801e6dcc((int)*(short *)(param_1 + 0xe),(int)*(short *)(param_1 + 0x12),0x1b,
               *(u8 *)(param_1 + 0x26));
  *(u8 *)(*(int *)(param_1 + 0x4c) + 0x52) = 1;
  FUN_80105864();
  return;
}
