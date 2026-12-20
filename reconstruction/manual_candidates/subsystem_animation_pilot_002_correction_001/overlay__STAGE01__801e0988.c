/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE01:0x801e0988.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);

void FUN_801e0988(int param_1)

{
  char cVar1;
  
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 0x51) = 1;
    *(u8 *)(param_1 + 0x52) = 0x21;
    FUN_8010488c(param_1,0x10);
    *(u8 *)(param_1 + 3) = 4;
  }
  return;
}


