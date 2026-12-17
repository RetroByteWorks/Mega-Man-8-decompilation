/* Diagnosis-driven pilot; original source preserved. */
/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern int FUN_80104a68();
void FUN_801e5f34(int param_1)

{
  int parent_1;
  parent_1 = *(int *)(param_1 + 0x4c);
  *(u16 *)(param_1 + 0xe) = *(u16 *)(parent_1 + 0xe);
  *(u16 *)(param_1 + 0x12) = *(u16 *)(parent_1 + 0x12);
  FUN_80104a68();
  return;
}
