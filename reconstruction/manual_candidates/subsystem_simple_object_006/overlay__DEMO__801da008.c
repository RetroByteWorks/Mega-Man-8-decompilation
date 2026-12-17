/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern u32 DAT_801b299a;
extern int FUN_801049c0();
void FUN_801da008(int param_1)

{
  if (*(char *)(param_1 + 2) == '\0') {
    if (DAT_801b299a == '\0') {
      *(u8 *)(param_1 + 2) = 1;
    }
  }
  else {
    FUN_801049c0();
  }
  return;
}
