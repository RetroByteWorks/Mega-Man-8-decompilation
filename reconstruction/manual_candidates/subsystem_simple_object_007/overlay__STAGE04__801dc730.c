/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801dc730.
 * Evidence: object_management; resident target 8010559c FUN_8010559c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010559c();
extern u32 DAT_801e6e38;
extern u32 DAT_801e6e39;

u8 * FUN_801dc730(int param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = (&DAT_801e6e38)[(uint)*(byte *)(param_1 + 7) * 6];
    puVar1[7] = (&DAT_801e6e39)[(uint)*(byte *)(param_1 + 7) * 6];
    *(u16 *)(puVar1 + 0xe) = *(u16 *)(param_1 + 0xe);
    *(short *)(puVar1 + 0x12) = *(short *)(param_1 + 0x12) + 2;
  }
  return puVar1;
}

