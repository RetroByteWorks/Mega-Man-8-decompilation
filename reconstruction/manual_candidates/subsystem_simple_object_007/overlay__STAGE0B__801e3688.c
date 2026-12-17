/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0B:0x801e3688.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();

void FUN_801e3688(int param_1)

{
  char *pcVar1;
  
  if (*(char *)(param_1 + 0x52) != '\0') {
    pcVar1 = *(char **)(param_1 + 0x14);
    if (((*pcVar1 != '\0') && (pcVar1[6] == '>')) && (*(int *)(pcVar1 + 0x1c) == param_1)) {
      FUN_80105864();
    }
    *(u32 *)(param_1 + 0x14) = 0;
    *(u8 *)(param_1 + 0x52) = 0;
  }
  return;
}

