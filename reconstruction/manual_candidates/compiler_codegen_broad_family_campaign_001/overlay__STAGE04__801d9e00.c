/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE04:0x801d9e00.
 * Family: F0013; mechanism: recurring-object-lifecycle-spawn-and-countdown.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int FUN_801da3c0();
extern int func_0x800fd100();
extern int func_0x801055e4();

void FUN_801d9e00(int param_1)

{
  char cVar1;
  u8 uVar2;
  short sVar3;
  u8 *puVar4;
  
  cVar1 = *(char *)(param_1 + 0x50);
  *(char *)(param_1 + 0x50) = cVar1 + -1;
  if (cVar1 == '\0') {
    puVar4 = (u8 *)func_0x801055e4();
    if (puVar4 != (u8 *)0x0) {
      *puVar4 = 1;
      puVar4[6] = 9;
      puVar4[7] = 4;
      sVar3 = *(short *)(param_1 + 0xe) + 10;
      if (*(char *)(param_1 + 0x25) == '\0') {
        sVar3 = *(short *)(param_1 + 0xe) + -10;
      }
      *(short *)(puVar4 + 0xe) = sVar3;
      *(short *)(puVar4 + 0x12) = *(short *)(param_1 + 0x12) + 0x18;
      uVar2 = *(u8 *)(param_1 + 7);
      puVar4[1] = 0;
      puVar4[0x51] = uVar2;
      func_0x800fd100(0x13f);
    }
    *(u8 *)(param_1 + 0x50) = 0xc;
    *(char *)(param_1 + 0x51) = *(char *)(param_1 + 0x51) + -1;
  }
  if (*(char *)(param_1 + 0x51) == '\0') {
    *(u32 *)(param_1 + 0x18) = 0x10000;
    *(u8 *)(param_1 + 0x50) = 0x20;
    *(u8 *)(param_1 + 0x54) = 2;
    *(u8 *)(param_1 + 2) = 0;
  }
  FUN_801da3c0(param_1);
  return;
}
