/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0B:0x801dabec.
 * Evidence: object_management; resident target 801055e4 FUN_801055e4 | family member overlay:STAGE03:801df880.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801055e4();

void FUN_801dabec(int param_1)

{
  short sVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)FUN_801055e4();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 1;
    puVar2[7] = 0;
    puVar2[0x26] = 8;
    if ((*(byte *)(param_1 + 7) & 0x80) == 0) {
      sVar1 = *(short *)(param_1 + 0xe) + 2;
    }
    else {
      sVar1 = *(short *)(param_1 + 0xe) + -2;
    }
    *(short *)(puVar2 + 0xe) = sVar1;
    sVar1 = *(short *)(param_1 + 0x12);
    puVar2[1] = 0;
    puVar2[2] = 0;
    *(short *)(puVar2 + 0x12) = sVar1 + 0x1c;
  }
  return;
}

