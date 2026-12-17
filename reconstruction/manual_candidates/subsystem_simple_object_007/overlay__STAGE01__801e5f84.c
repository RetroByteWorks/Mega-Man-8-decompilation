/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE01:0x801e5f84.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801058bc();
extern int FUN_80105ea4();
extern u32 DAT_8015e24a;
extern u32 DAT_801e7014;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e5f84(int param_1)

{
  int iVar1;
  
  iVar1 = FUN_80105ea4(param_1,0xf);
  if (iVar1 == 0) {
    if (*(short *)(&DAT_801e7014 + (uint)*(byte *)(param_1 + 7) * 0xc) <= DAT_8015e24a) {
      *(u8 *)(param_1 + 0x14) = 0;
      *(u8 *)(param_1 + 0x15) = 1;
      *(char *)(param_1 + 1) = *(char *)(param_1 + 1) + '\x01';
    }
  }
  else {
    FUN_801058bc(param_1);
  }
  return;
}

