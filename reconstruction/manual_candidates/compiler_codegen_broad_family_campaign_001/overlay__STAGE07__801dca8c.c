/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE07:0x801dca8c.
 * Family: F0529; mechanism: structural-twin-movement-state-transition.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x8010488c();

void FUN_801dca8c(int param_1)

{
  if ((*(char *)(param_1 + 4) == '\0') && (1 < *(u8 *)(param_1 + 0x58))) {
    *(u8 *)(param_1 + 0x58) = 0;
    *(u8 *)(param_1 + 0x52) = 5;
    func_0x8010488c(param_1,4);
    *(u32 *)(param_1 + 0x18) = 0x20000;
    *(u8 *)(param_1 + 3) = 4;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}
