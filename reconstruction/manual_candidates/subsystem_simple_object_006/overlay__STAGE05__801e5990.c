/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801047c8();
extern int FUN_80104a68();
extern int FUN_801058bc();
extern int FUN_801e59dc();
void FUN_801e5990(u32 param_1)

{
  char cVar1;
  
  FUN_801e59dc();
  FUN_80104a68(param_1);
  cVar1 = FUN_801047c8(param_1);
  if (cVar1 == '\0') {
    FUN_801058bc(param_1);
  }
  return;
}
