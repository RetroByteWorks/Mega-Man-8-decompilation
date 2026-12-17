/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0B:0x801daa04.
 * Evidence: object_management; resident target 801055e4 FUN_801055e4 | family member overlay:STAGE03:801df698.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801055e4();

void FUN_801daa04(int param_1)

{
  short sVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)FUN_801055e4();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 0x11;
    puVar2[7] = 0xd6;
    puVar2[0x26] = 8;
    *(short *)(puVar2 + 0xe) = *(short *)(param_1 + 0xe) + -3;
    sVar1 = *(short *)(param_1 + 0x12);
    puVar2[1] = 0;
    *(short *)(puVar2 + 0x12) = sVar1 + 6;
  }
  return;
}

