/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0D:0x801da6e8.
 * Family: F0091; mechanism: structural-twin-animation-initialization.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x8010488c();

void FUN_801da6e8(int param_1)

{
  u8 uVar1;
  
  uVar1 = 0x11;
  if ((*(u8 *)(param_1 + 0x25) & 0x40) != 0) {
    uVar1 = 0x12;
  }
  *(u8 *)(*(int *)(param_1 + 0x58) + 0x15) = uVar1;
  *(u16 *)(*(int *)(param_1 + 0x58) + 0x16) = *(u16 *)(param_1 + 0xe);
  *(u8 *)(param_1 + 0x51) = 1;
  *(u8 *)(param_1 + 0x52) = 0xe;
  func_0x8010488c(param_1,7);
  *(u8 *)(param_1 + 3) = 2;
  return;
}
