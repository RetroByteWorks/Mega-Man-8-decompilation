/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE01:0x801e4fb0.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();

void FUN_801e4fb0(int param_1)

{
  char *pcVar1;
  
  pcVar1 = *(char **)(param_1 + 0x44);
  if ((*pcVar1 == '\0') || (pcVar1[6] != '\b')) {
    FUN_80105864();
  }
  else {
    *(u32 *)(param_1 + 0xc) = *(u32 *)(pcVar1 + 0xc);
    *(u32 *)(param_1 + 0x10) = *(u32 *)(pcVar1 + 0x10);
  }
  return;
}

