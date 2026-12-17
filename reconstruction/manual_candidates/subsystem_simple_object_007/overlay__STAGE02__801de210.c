/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE02:0x801de210.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010488c();
extern int FUN_801dfb40();

void FUN_801de210(int param_1)

{
  FUN_801dfb40();
  if (*(char *)(param_1 + 3) != '\0') {
    FUN_8010488c(param_1,0x17);
    *(u8 *)(param_1 + 2) = 5;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

