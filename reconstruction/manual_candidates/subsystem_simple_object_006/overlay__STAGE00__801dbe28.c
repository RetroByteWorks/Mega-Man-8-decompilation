/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801dbe28(int param_1)

{
  if (*(char *)(*(int *)(param_1 + 0x54) + 0x5e) == '\x01') {
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
    FUN_8010488c(param_1,*(char *)(param_1 + 7) + '#');
  }
  return;
}
