/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE03:0x801df698.
 * Family: F0262; mechanism: structural-twin-object-spawn-initialization.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x801055e4();

void FUN_801df698(int param_1)

{
  short sVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)func_0x801055e4();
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
