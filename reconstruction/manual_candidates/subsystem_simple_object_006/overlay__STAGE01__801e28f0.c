/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010544c();
extern int FUN_80105864();
extern int FUN_8012ae08();
void FUN_801e28f0(u32 param_1)

{
  FUN_8010544c(param_1,0x2c);
  FUN_8012ae08(param_1,0x1a);
  FUN_8012ae08(param_1,0x1b);
  FUN_80105864(param_1);
  return;
}
