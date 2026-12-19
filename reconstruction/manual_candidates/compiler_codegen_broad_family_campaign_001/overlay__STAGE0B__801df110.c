/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0B:0x801df110.
 * Family: F0192; mechanism: recurring-animation-state-dispatch.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int FUN_801df920();
extern int func_0x8010488c();
extern int func_0x801049c0();
extern int func_0x80106214();

void FUN_801df110(int param_1)

{
  int iVar1;
  
  if (*(char *)(param_1 + 3) == '\0') {
    func_0x80106214();
    *(u8 *)(param_1 + 3) = 1;
  }
  else {
    iVar1 = FUN_801df920(param_1);
    if (iVar1 != 0) {
      return;
    }
    if (*(short *)(param_1 + 0x2e) < 0) {
      *(u8 *)(param_1 + 2) = 2;
      *(u8 *)(param_1 + 0x43) = 0;
      *(u8 *)(param_1 + 3) = 0;
      *(u8 *)(param_1 + 0x54) = 0x3c;
      func_0x8010488c(param_1,1);
    }
  }
  func_0x801049c0(param_1);
  return;
}
