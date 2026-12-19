/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE04:0x801d8be4.
 * Family: F0150; mechanism: recurring-object-management-linked-record-countdown.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int func_0x801058bc();

void FUN_801d8be4(int param_1)

{
  char cVar1;
  char *pcVar2;
  
  pcVar2 = *(char **)(param_1 + 0x54);
  if ((((pcVar2 != (char *)0x0) && (*pcVar2 != '\0')) &&
      ((*(uint *)(pcVar2 + 4) & 0xffff0000) == 0x1080000)) &&
     (cVar1 = pcVar2[0x52], pcVar2[0x52] = cVar1 - 1U, (int)((uint)(u8)(cVar1 - 1U) << 0x18) < 0))
  {
    pcVar2[0x52] = '\0';
  }
  func_0x801058bc();
  return;
}
