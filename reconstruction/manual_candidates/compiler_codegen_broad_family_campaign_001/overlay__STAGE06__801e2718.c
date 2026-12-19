/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE06:0x801e2718.
 * Family: F0193; mechanism: recurring-animation-state-transition.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x8010488c();
extern int func_0x801049c0();
extern int func_0x80104ccc();
extern int func_0x80106214();

void FUN_801e2718(int param_1)

{
  func_0x80104ccc();
  if (*(int *)(param_1 + 0x18) < -0x60000) {
    *(u32 *)(param_1 + 0x18) = 0xfffa0000;
  }
  func_0x80106214(param_1);
  if (*(char *)(param_1 + 3) == '\0') {
    if ((*(u8 *)(param_1 + 0x33) & 0x80) != 0) {
      *(u32 *)(param_1 + 0x18) = 0;
      *(u32 *)(param_1 + 0x20) = 0;
      func_0x8010488c(param_1,4);
      *(u8 *)(param_1 + 3) = 1;
      *(u8 *)(param_1 + 0x43) = 0;
    }
  }
  else if ((*(u8 *)(param_1 + 0x33) & 0x80) == 0) {
    func_0x8010488c(param_1,3);
    *(u32 *)(param_1 + 0x20) = 0x4000;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 0x43) = 1;
  }
  else {
    if (*(short *)(param_1 + 0x2e) < 0) {
      func_0x8010488c(param_1,1);
      *(u8 *)(param_1 + 2) = 2;
      *(u8 *)(param_1 + 0x54) = 0x3c;
    }
    func_0x801049c0(param_1);
  }
  return;
}
