/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern u32 DAT_801b29a0;
extern int FUN_80104a68();
extern int FUN_80105864();
void FUN_801f6244(void)

{
  if (DAT_801b29a0 == -1) {
    FUN_80104a68();
  }
  else {
    FUN_80105864();
  }
  return;
}
