/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0C:0x801e8ae4.
 * Evidence: object_management; resident target 801055e4 FUN_801055e4.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801055e4();
extern u32 DAT_801d2928;
extern u32 DAT_801d292c;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e8ae4(u32 param_1,char param_2)

{
  short sVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)FUN_801055e4();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 0x5f;
    puVar2[7] = param_2;
    *(short *)(puVar2 + 0xe) = DAT_801d2928 + 0xf0;
    sVar1 = DAT_801d292c;
    puVar2[1] = 0;
    puVar2[2] = 0;
    puVar2[3] = 0;
    puVar2[4] = 0;
    *(short *)(puVar2 + 0x12) = sVar1 + -0x10;
    if (param_2 == '\x01') {
      *(short *)(puVar2 + 0xe) = *(short *)(puVar2 + 0xe) + 0x20;
    }
  }
  return;
}

