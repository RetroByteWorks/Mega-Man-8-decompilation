/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801049c0();
extern code PTR_FUN_801f8780[];
void FUN_801e4294(int param_1)

{
  FUN_801049c0();
  PTR_FUN_801f8780[*(u8 *)(param_1 + 3)](param_1);
  return;
}
