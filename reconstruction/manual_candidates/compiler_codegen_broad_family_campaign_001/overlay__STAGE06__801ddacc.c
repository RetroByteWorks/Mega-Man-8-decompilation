/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE06:0x801ddacc.
 * Family: F0477; mechanism: recurring-object-lifecycle-pool-management.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x801055e4();

u8 * FUN_801ddacc(int param_1,char param_2,char param_3,u8 param_4)

{
  u8 uVar1;
  short sVar2;
  u8 *puVar3;
  
  puVar3 = (u8 *)func_0x801055e4();
  if (puVar3 != (u8 *)0x0) {
    *puVar3 = 1;
    puVar3[6] = 0x3b;
    puVar3[7] = param_4;
    if ((*(u8 *)(param_1 + 0x25) & 0x40) == 0) {
      sVar2 = (short)param_2;
    }
    else {
      sVar2 = -(short)param_2;
    }
    *(short *)(puVar3 + 0xe) = *(short *)(param_1 + 0xe) + sVar2;
    *(short *)(puVar3 + 0x12) = (short)param_3 + *(short *)(param_1 + 0x12);
    uVar1 = *(u8 *)(param_1 + 0x25);
    *(int *)(puVar3 + 0x4c) = param_1;
    puVar3[0x25] = uVar1;
  }
  return puVar3;
}
