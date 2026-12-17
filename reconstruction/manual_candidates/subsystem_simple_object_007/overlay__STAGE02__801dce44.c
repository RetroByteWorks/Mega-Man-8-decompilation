/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE02:0x801dce44.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern int FUN_80108e84();
extern int FUN_8012a5fc();

void FUN_801dce44(int param_1)

{
  char cVar1;
  
  cVar1 = *(char *)(param_1 + 0x58);
  *(char *)(param_1 + 0x58) = cVar1 + -1;
  if (cVar1 == '\0') {
    FUN_80108e84();
    FUN_8012a5fc(param_1,0);
    FUN_80105864(param_1);
  }
  return;
}

