/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE01:0x801e08b8.
 * Family: F0096; mechanism: structural-twin-movement-animation-transition.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x8010488c();
extern int func_0x80104ccc();
extern int func_0x80106214();

void FUN_801e08b8(int param_1)

{
  func_0x80104ccc();
  func_0x80106214(param_1);
  if ((*(u8 *)(param_1 + 0x33) & 0x80) != 0) {
    *(u8 *)(param_1 + 0x51) = 1;
    *(u8 *)(param_1 + 0x52) = 0x1e;
    func_0x8010488c(param_1,0xe);
    *(u8 *)(param_1 + 0x54) = 4;
    *(u8 *)(param_1 + 0x43) = 0;
    *(u8 *)(param_1 + 3) = 2;
  }
  return;
}
