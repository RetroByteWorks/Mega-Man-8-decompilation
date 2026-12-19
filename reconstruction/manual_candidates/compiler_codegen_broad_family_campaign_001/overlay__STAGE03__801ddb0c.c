/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE03:0x801ddb0c.
 * Family: F0237; mechanism: structural-twin-collision-state-update.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x8010757c();

int FUN_801ddb0c(int param_1)

{
  int iVar1;
  
  *(u8 *)(param_1 + 0x46) = 0;
  iVar1 = func_0x8010757c();
  *(u8 *)(param_1 + 0x46) = 1;
  if (iVar1 == 2) {
    *(u8 *)(param_1 + 0x24) = 0;
  }
  else {
    *(u8 *)(param_1 + 0x24) = *(u8 *)(param_1 + 0x5b);
  }
  if (iVar1 == 4) {
    *(u8 *)(param_1 + 1) = 4;
    *(u8 *)(param_1 + 2) = 0;
  }
  return iVar1;
}
