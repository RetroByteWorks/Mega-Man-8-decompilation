/* Assembly-guided iterative C matching pilot 002.
 * Identity: overlay:STAGE06:801e4354.
 * Evidence variant: proven table-index scale correction; GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e4354.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_80105864();

void FUN_801e4354(int param_1)

{
    int mm8_codegen_temp;
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x38);
  PTR_FUN_801e5c70[*(byte *)(param_1 + 1)]();
  *(u16 *)(param_1 + 0xe) = *(u16 *)(iVar1 + 0xe);
  *(u16 *)(param_1 + 0x12) = *(u16 *)(iVar1 + 0x12);
  if ((*(char *)(iVar1 + 1) == '\x04') || (*(char *)(iVar1 + 0x5b) != '\0')) {
    mm8_codegen_temp = param_1;
    FUN_80105864(mm8_codegen_temp);
  }
  return;
}

