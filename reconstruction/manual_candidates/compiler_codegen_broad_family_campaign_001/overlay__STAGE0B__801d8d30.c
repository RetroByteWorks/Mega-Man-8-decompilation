/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0B:0x801d8d30.
 * Family: F0151; mechanism: recurring-object-management-linked-record-update.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern int FUN_801d8ec4();
extern int func_0x8010559c();

void FUN_801d8d30(int param_1)

{
  char cVar1;
  uint uVar2;
  u8 *puVar3;
  
  if ((((*(char *)(param_1 + 2) == '\0') && (uVar2 = FUN_801d8ec4(), uVar2 < 8)) &&
      (cVar1 = *(char *)(param_1 + 0x50) + -1, *(char *)(param_1 + 0x50) = cVar1, cVar1 == '\0')) &&
     (puVar3 = (u8 *)func_0x8010559c(), puVar3 != (u8 *)0x0)) {
    *puVar3 = 1;
    puVar3[6] = 8;
    puVar3[7] = 3;
    *(u32 *)(puVar3 + 0xc) = *(u32 *)(param_1 + 0xc);
    *(int *)(puVar3 + 0x10) = *(int *)(param_1 + 0x10) + 0x2a0000;
    if (*(char *)(param_1 + 7) == '\x01') {
      *(char *)(param_1 + 0x52) = *(char *)(param_1 + 0x52) + '\x01';
      *(int *)(puVar3 + 0x54) = param_1;
      *(u8 *)(param_1 + 0x50) = 0x80;
    }
    else {
      *(char *)(param_1 + 2) = *(char *)(param_1 + 2) + '\x01';
      *(u32 *)(puVar3 + 0x54) = 0;
    }
  }
  return;
}
