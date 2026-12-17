/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801ddae8.
 * Evidence: movement; resident target 80104c34 FUN_80104c34 | family member overlay:STAGE03:801e23a8.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104c34();
extern int FUN_801df14c();

void FUN_801ddae8(int param_1)

{
  char cVar1;
  
  FUN_80104c34();
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 2) = 4;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  FUN_801df14c(param_1);
  return;
}

