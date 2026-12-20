/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE00:0x801daa14.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);

void FUN_801daa14(int param_1)

{
  u32 uVar1;
  
  uVar1 = 0x20000;
  *(char *)(param_1 + 4) = *(char *)(param_1 + 4) + '\x01';
  if ((*(byte *)(param_1 + 0x25) & 0x40) != 0) {
    uVar1 = 0xfffe0000;
  }
  *(u32 *)(param_1 + 0x18) = 0x5c000;
  *(u32 *)(param_1 + 0x14) = uVar1;
  *(u32 *)(param_1 + 0x20) = 0x4000;
  FUN_8010488c(param_1,0xe);
  return;
}


