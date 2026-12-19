/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE08:0x801dd9c4.
 * Family: F0596; mechanism: structural-twin-animation-initialization.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int FUN_801de1b0();
extern int func_0x8010488c();

void FUN_801dd9c4(int param_1)

{
  if (*(char *)(param_1 + 4) == '\0') {
    *(u32 *)(param_1 + 0x18) = 0x5c000;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x20) = 0x4000;
    func_0x8010488c(param_1,1);
    *(u8 *)(param_1 + 0x5f) = 0x80;
    *(u8 *)(param_1 + 0x5e) = 0x80;
    *(u8 *)(param_1 + 4) = 1;
  }
  FUN_801de1b0(param_1);
  return;
}
