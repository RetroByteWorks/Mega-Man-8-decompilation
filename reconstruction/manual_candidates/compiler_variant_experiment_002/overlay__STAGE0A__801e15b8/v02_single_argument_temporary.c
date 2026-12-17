/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE0A:801e15b8.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0A:0x801e15b8.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern int FUN_801e1818();

void FUN_801e15b8(int param_1)

{
    int mm8_codegen_temp;
  int iVar1;
  
  iVar1 = FUN_801e1818();
  if (iVar1 == 0) {
    mm8_codegen_temp = param_1;
    FUN_80105864(mm8_codegen_temp);
  }
  else {
    PTR_LAB_801e21b8[*(byte *)(param_1 + 1)](param_1);
  }
  return;
}

