/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE03:0x801e748c.
 * Family: F0346; mechanism: recurring-object-cleanup-and-collision-dispatch.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern u32 DAT_80170574;
extern int func_0x801049c0();
extern int func_0x80104a68();
extern int func_0x80104ccc();
extern int func_0x80105864();
extern int func_0x80111ff4();

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e748c(int param_1)

{
  short sVar1;
  
  func_0x80104ccc();
  if ((DAT_80170574 & 1) != 0) {
    if ((DAT_80170574 & 0x10) == 0) {
      sVar1 = *(short *)(param_1 + 0x12) + 1;
    }
    else {
      sVar1 = *(short *)(param_1 + 0x12) + -1;
    }
    *(short *)(param_1 + 0x12) = sVar1;
  }
  func_0x80111ff4(param_1);
  func_0x801049c0(param_1);
  func_0x80104a68(param_1);
  if (*(char *)(param_1 + 5) == '\0') {
    func_0x80105864(param_1);
  }
  return;
}
