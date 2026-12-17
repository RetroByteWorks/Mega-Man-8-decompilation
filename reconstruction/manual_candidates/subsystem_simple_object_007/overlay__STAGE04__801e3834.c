/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801e3834.
 * Evidence: movement; resident target 80105120 FUN_80105120.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105120();
extern u32 DAT_801e730b;

void FUN_801e3834(int param_1)

{
  FUN_80105120(param_1,(int)((uint)(byte)(&DAT_801e730b)[(uint)*(byte *)(param_1 + 7) * 8] <<
                               0x18) >> 0x14,*(u8 *)(param_1 + 0x56));
  *(u8 *)(param_1 + 0x50) = 0x30;
  *(u8 *)(param_1 + 0x54) = 1;
  *(u8 *)(param_1 + 0x51) = 0;
  *(u8 *)(param_1 + 0x55) = 0;
  *(u8 *)(param_1 + 0x57) = 0x3c;
  return;
}

