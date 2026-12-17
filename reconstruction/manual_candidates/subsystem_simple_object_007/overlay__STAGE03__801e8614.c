/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e8614.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80102ef4();
extern int FUN_801047c8();
extern int FUN_801058bc();

void FUN_801e8614(int param_1)

{
  int iVar1;
  
  if (*(char *)(param_1 + 2) == '\0') {
    *(u8 *)(param_1 + 2) = 1;
    FUN_80102ef4(0,(int)*(short *)(param_1 + 0xe),(int)*(short *)(param_1 + 0x12));
  }
  iVar1 = FUN_801047c8(param_1);
  if (iVar1 == 0) {
    FUN_801058bc(param_1);
  }
  return;
}

