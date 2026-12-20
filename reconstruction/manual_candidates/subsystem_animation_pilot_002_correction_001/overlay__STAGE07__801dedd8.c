/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE07:0x801dedd8.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);
extern u32 DAT_80159fbb;
extern u32 DAT_801703f6;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801dedd8(int param_1)

{
  u16 uVar1;
  
  *(u8 *)(param_1 + 1) = 1;
  *(u8 *)(param_1 + 0x27) = 0x57;
  *(u8 *)(param_1 + 0x24) = DAT_80159fbb;
  uVar1 = DAT_801703f6;
  *(u8 *)(param_1 + 0x26) = 0xb;
  *(u8 *)(param_1 + 0x25) = 0;
  *(u16 *)(param_1 + 0x2c) = uVar1;
  FUN_8010488c(param_1,5);
  return;
}


