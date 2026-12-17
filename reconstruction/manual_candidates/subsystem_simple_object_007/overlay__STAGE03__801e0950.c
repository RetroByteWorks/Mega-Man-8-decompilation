/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e0950.
 * Evidence: object_management; resident target 8010559c FUN_8010559c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010544c();
extern int FUN_8010559c();
extern int FUN_801e0950();

u8 * FUN_801e0950(int param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x25;
    puVar1[7] = 4;
    *(short *)(puVar1 + 0xe) = *(short *)(param_1 + 0xe) + -0x1d;
    *(u16 *)(puVar1 + 0x12) = *(u16 *)(param_1 + 0x12);
    FUN_8010544c(param_1,0xb);
  }
  return puVar1;
}

