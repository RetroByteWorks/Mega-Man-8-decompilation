/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801e3948.
 * Evidence: movement; resident target 80105120 FUN_80105120.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105120();
extern u32 DAT_801e730b;

void FUN_801e3948(int param_1)

{
  char cVar1;
  
  cVar1 = (&DAT_801e730b)[(uint)*(byte *)(param_1 + 7) * 8];
  if ((*(byte *)(param_1 + 0x25) & 0x40) != 0) {
    cVar1 = -cVar1;
  }
  FUN_80105120(param_1,0x400,cVar1 + 0x80);
  *(u32 *)(param_1 + 0x20) = 0x4000;
  *(u8 *)(param_1 + 0x47) = 2;
  return;
}

