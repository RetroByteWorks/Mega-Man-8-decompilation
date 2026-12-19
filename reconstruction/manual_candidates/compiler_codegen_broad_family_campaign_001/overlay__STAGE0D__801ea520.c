/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0D:0x801ea520.
 * Family: F0190; mechanism: structural-twin-object-pool-allocation.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x801091a4();

int FUN_801ea520(short param_1,short param_2,u8 param_3,u8 param_4)

{
  int iVar1;
  
  iVar1 = func_0x801091a4((int)param_1,(int)param_2,0x80);
  if (iVar1 != 0) {
    *(u8 *)(iVar1 + 0x27) = 0x7b;
    *(u8 *)(iVar1 + 0x24) = 0x2a;
    *(u8 *)(iVar1 + 0x38) = param_3;
    *(u8 *)(iVar1 + 0x26) = param_4;
  }
  return iVar1;
}
