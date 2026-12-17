/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_80105864();
extern int FUN_80108e84();
extern int FUN_8012ae08();
void FUN_801e3d0c(int param_1)

{
  FUN_80108e84();
  FUN_8012ae08(param_1,*(u8 *)(param_1 + 7) + 0x31);
  *(u8 *)(param_1 + 0x4c) = 2;
  FUN_80105864();
  return;
}
