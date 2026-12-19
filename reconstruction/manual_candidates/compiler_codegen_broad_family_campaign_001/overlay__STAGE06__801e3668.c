/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE06:0x801e3668.
 * Family: F0505; mechanism: recurring-collision-cleanup-and-object-dispatch.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x801058bc();
extern int func_0x801072a0();
extern int func_0x8010757c();
extern int func_0x80108e84();
extern int func_0x8012a5fc();
extern int func_0x8012ae08();

void FUN_801e3668(int param_1)

{
  char cVar1;
  
  cVar1 = func_0x8010757c();
  if (cVar1 != '\0') {
    *(u8 *)(param_1 + 0x24) = 0;
  }
  if (cVar1 == '\x04') {
    func_0x80108e84(param_1);
    func_0x8012a5fc(param_1,0);
    func_0x8012ae08(param_1,0x33);
    func_0x801058bc(param_1);
  }
  else {
    func_0x801072a0(param_1);
  }
  return;
}
