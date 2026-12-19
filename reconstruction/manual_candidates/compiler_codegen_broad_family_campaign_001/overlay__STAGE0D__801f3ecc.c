/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0D:0x801f3ecc.
 * Family: F0559; mechanism: structural-twin-linked-object-management.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int FUN_801f3f38();
extern int func_0x801049c0();

void FUN_801f3ecc(int param_1)

{
  int iVar1;
  int iVar2;
  
  iVar2 = *(int *)(param_1 + 0x4c);
  if ((*(char *)(param_1 + 3) == '\0') && (iVar1 = FUN_801f3f38(), iVar1 != 0)) {
    *(char *)(iVar2 + 0x58) = *(char *)(iVar2 + 0x58) + '\x01';
    *(u8 *)(param_1 + 3) = 1;
  }
  func_0x801049c0(param_1);
  return;
}
