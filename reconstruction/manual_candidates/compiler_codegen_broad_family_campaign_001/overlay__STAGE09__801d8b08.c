/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE09:0x801d8b08.
 * Family: F0194; mechanism: recurring-animation-timer-and-state-update.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x8010488c();
extern int func_0x801049c0();
extern int func_0x80104ccc();
extern int func_0x80106214();

void FUN_801d8b08(int param_1)

{
  func_0x80104ccc();
  func_0x80106214(param_1);
  if (((*(u8 *)(param_1 + 0x33) & 0x40) != 0) || (*(int *)(param_1 + 0x18) < 1)) {
    *(u32 *)(param_1 + 0x18) = 0;
    func_0x8010488c(param_1,3);
    *(u8 *)(param_1 + 2) = 1;
    *(u8 *)(param_1 + 3) = 0;
  }
  func_0x801049c0(param_1);
  return;
}
