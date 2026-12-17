/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e8674.
 * Evidence: object_management; resident target 80105dbc FUN_80105dbc | resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern int FUN_80105dbc();
extern int FUN_801e86e0();
extern int FUN_801e886c();

void FUN_801e8674(int param_1)

{
  int iVar1;
  
  if (*(char *)(param_1 + 1) == '\0') {
    iVar1 = FUN_80105dbc(param_1,0x16);
    if (iVar1 != 0) {
      FUN_80105864(param_1);
      return;
    }
    *(u8 *)(param_1 + 1) = 1;
    *(u8 *)(param_1 + 0x45) = 1;
  }
  FUN_801e86e0(param_1);
  FUN_801e886c(param_1);
  return;
}

