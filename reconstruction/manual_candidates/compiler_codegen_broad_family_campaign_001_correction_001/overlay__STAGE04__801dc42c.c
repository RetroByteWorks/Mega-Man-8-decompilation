/* Assembly-guided manual reconstruction; broad family campaign 001 correction 001.
 * Identity: overlay:STAGE04:0x801dc42c.
 * Family: F0372; mechanism: structural-twin-byte-countdown-animation.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * Correction 001 changes only evidence-backed unsigned literal spellings; it is not a speculative compiler variant. */
#include "../compiler_codegen_broad_family_campaign_001/mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int FUN_801dc5c0();

void FUN_801dc42c(int param_1)

{
  char cVar1;
  
  if (*(char *)(param_1 + 3) == '\0') {
    *(u8 *)(param_1 + 0x52) = 0x18U;
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  }
  cVar1 = *(char *)(param_1 + 0x52) + -1;
  *(char *)(param_1 + 0x52) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 3) = 0;
    *(char *)(param_1 + 2) = *(char *)(param_1 + 2) + '\x01';
  }
  FUN_801dc5c0();
  return;
}
