/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern u32 DAT_8015e23c;
extern int FUN_801049c0();
extern int FUN_801076cc();
void FUN_801e4728(int param_1)

{
    int mm8_codegen_temp;
  int iVar1;
  
  iVar1 = FUN_801076cc(param_1,&DAT_8015e23c);
  if (iVar1 != 0) {
    *(u8 *)(param_1 + 1) = 2;
  }
  mm8_codegen_temp = param_1;
  FUN_801049c0(mm8_codegen_temp);
  return;
}
