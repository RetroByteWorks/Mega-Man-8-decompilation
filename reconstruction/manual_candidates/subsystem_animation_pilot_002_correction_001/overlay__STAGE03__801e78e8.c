/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE03:0x801e78e8.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);

void FUN_801e78e8(int param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x44);
  *(u16 *)(param_1 + 0xe) = *(u16 *)(iVar1 + 0xe);
  *(u16 *)(param_1 + 0x12) = *(u16 *)(iVar1 + 0x12);
  if (*(char *)(param_1 + 0x49) != *(char *)(iVar1 + 0x49)) {
    *(u8 *)(param_1 + 0x49) = *(u8 *)(iVar1 + 0x49);
    FUN_8010488c(param_1,*(byte *)(param_1 + 0x49) + 1);
  }
  return;
}


