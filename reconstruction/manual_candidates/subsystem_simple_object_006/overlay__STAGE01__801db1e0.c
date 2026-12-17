/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801058bc();
extern int FUN_80108e84();
extern int FUN_8012a5fc();
void FUN_801db1e0(int param_1)

{
  FUN_80108e84();
  if (*(char *)(param_1 + 7) != '\x02') {
    FUN_8012a5fc(param_1,6);
  }
  FUN_801058bc(param_1);
  return;
}
