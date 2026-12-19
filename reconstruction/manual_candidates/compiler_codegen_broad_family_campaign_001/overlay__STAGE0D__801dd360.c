/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0D:0x801dd360.
 * Family: F0275; mechanism: structural-twin-animation-state-transition.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern u32 DAT_801cf53c;
extern int func_0x8010488c();

void FUN_801dd360(int param_1)

{
  if ((*(short *)(param_1 + 0x2e) < 0) && (DAT_801cf53c == '\0')) {
    *(u32 *)(param_1 + 0x18) = 0xfffa0000;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u8 *)(param_1 + 0x50) = 8;
    func_0x8010488c(param_1,0);
    *(u8 *)(param_1 + 2) = 6;
    *(u8 *)(param_1 + 3) = 0;
  }
  return;
}
