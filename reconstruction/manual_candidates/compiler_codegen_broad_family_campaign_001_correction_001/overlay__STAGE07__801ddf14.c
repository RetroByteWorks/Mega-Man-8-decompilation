/* Assembly-guided manual reconstruction; broad family campaign 001 correction 001.
 * Identity: overlay:STAGE07:0x801ddf14.
 * Family: F0559; mechanism: structural-twin-linked-object-management.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * Correction 001 changes only evidence-backed unsigned literal spellings; it is not a speculative compiler variant. */
#include "../compiler_codegen_broad_family_campaign_001/mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int FUN_801ddf80();
extern int func_0x801049c0();

void FUN_801ddf14(int param_1)

{
  int iVar1;
  int iVar2;
  
  iVar2 = *(int *)(param_1 + 0x4c);
  if ((*(char *)(param_1 + 3) == '\0') && (iVar1 = FUN_801ddf80(), iVar1 != 0)) {
    *(char *)(iVar2 + 0x58) = *(char *)(iVar2 + 0x58) + '\x01';
    *(u8 *)(param_1 + 3) = 1U;
  }
  func_0x801049c0(param_1);
  return;
}
