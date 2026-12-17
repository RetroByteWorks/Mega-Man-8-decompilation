/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801e9994(int param_1)

{
  if (*(char *)(param_1 + 3) == '\0') {
    FUN_8010488c(param_1,0);
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  }
  return;
}
