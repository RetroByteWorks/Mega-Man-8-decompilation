/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE03:0x801e2f14.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801e38d0();
extern int FUN_801e3a0c();

void FUN_801e2f14(int param_1)

{
  char cVar1;
  
  FUN_801e38d0();
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
    FUN_8010488c(param_1,0);
  }
  FUN_801e3a0c(param_1);
  return;
}

