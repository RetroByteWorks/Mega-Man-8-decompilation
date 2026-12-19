/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0C:0x801da84c.
 * Family: F0222; mechanism: recurring-object-pool-spawn-with-position-deltas.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x801055e4();

u8 * FUN_801da84c(int param_1,int param_2,short param_3,short param_4)

{
  u8 uVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)func_0x801055e4(param_2);
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 0x13;
    uVar1 = 4;
    if (param_3 == 0) {
      uVar1 = 5;
    }
    puVar2[7] = uVar1;
    *(short *)(puVar2 + 0xe) = param_3 + *(short *)(param_2 + 0xe);
    *(short *)(puVar2 + 0x12) = param_4 + *(short *)(param_2 + 0x12);
    uVar1 = *(u8 *)(param_1 + 0x25);
    puVar2[0x58] = 0;
    puVar2[0x25] = uVar1;
  }
  return puVar2;
}
