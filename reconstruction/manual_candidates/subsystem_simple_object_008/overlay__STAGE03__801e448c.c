/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE03:0x801e448c.
 * Evidence: collision; resident target 8010757c FUN_8010757c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010757c();
extern u32 DAT_801e9e2c;

bool FUN_801e448c(int param_1)

{
  int iVar1;
  
  *(undefined **)(param_1 + 0x3c) = &DAT_801e9e2c;
  *(u8 *)(param_1 + 0x44) = 7;
  iVar1 = FUN_8010757c();
  if (iVar1 == 1) {
    *(u8 *)(param_1 + 2) = 4;
    *(u8 *)(param_1 + 3) = 0;
  }
  return iVar1 == 1;
}

