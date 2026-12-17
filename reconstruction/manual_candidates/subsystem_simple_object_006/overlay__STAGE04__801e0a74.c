/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_80105864();
extern int FUN_80108e84();
extern int FUN_8012a5fc();
void FUN_801e0a74(u32 param_1)

{
  FUN_80108e84();
  FUN_8012a5fc(param_1,0);
  FUN_80105864(param_1);
  return;
}
