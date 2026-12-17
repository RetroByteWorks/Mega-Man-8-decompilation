/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801dc94c.
 * Evidence: object_management; resident target 8010559c FUN_8010559c | family member overlay:STAGE01:801e30f8.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010559c();
extern u32 DAT_801b29a0;

void FUN_801dc94c(int param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    puVar1[6] = 0x2c;
    *puVar1 = 1;
    puVar1[7] = 2;
    *(u32 *)(puVar1 + 0xc) = *(u32 *)(param_1 + 0xc);
    *(u32 *)(puVar1 + 0x10) = *(u32 *)(param_1 + 0x10);
    *(u8 *)(param_1 + 0x51) = 1;
    *(u8 **)(param_1 + 0x1c) = puVar1;
    DAT_801b29a0 = DAT_801b29a0 + '\x01';
  }
  return;
}

