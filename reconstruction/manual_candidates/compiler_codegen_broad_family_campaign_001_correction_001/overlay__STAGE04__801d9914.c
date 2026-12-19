/* Assembly-guided manual reconstruction; broad family campaign 001 correction 001.
 * Identity: overlay:STAGE04:0x801d9914.
 * Family: F0051; mechanism: structural-twin-linked-object-flag-update.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * Correction 001 changes only evidence-backed unsigned literal spellings; it is not a speculative compiler variant. */
#include "../compiler_codegen_broad_family_campaign_001/mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x801093fc();

void FUN_801d9914(int param_1,char param_2)

{
  char *pcVar1;
  
  pcVar1 = (char *)func_0x801093fc(param_1 + 0x54);
  if (((*(char *)(param_1 + 0x58) != '\0') && (*pcVar1 != '\0')) && (pcVar1[6] == 0x0eU)) {
    pcVar1[0x52] = param_2;
  }
  return;
}
