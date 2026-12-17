/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE07:0x801df020.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();

void FUN_801df020(int param_1)

{
  FUN_801049c0();
  *(char *)(param_1 + 0x38) = *(char *)(param_1 + 0x38) + -1;
  if (*(char *)(param_1 + 0x38) == '\0') {
    *(u8 *)(param_1 + 1) = 1;
    FUN_8010488c(param_1,5);
  }
  return;
}

