/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE04:0x801da3c0.
 * Family: F0019; mechanism: recurring-object-lifecycle-spawn-and-countdown.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern u32 DAT_8015e24a;
extern int func_0x801055e4();

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801da3c0(int param_1)

{
  u8 uVar1;
  u16 uVar2;
  short sVar3;
  u8 *puVar4;
  u32 uVar5;
  char *pcVar6;
  int iVar7;
  u32 *puVar8;
  
  if (*(char *)(param_1 + 7) != '\0') {
    puVar8 = (u32 *)(param_1 + 0x58);
    if ((*(char *)(param_1 + 0x52) == '\0') && (*(short *)(param_1 + 0x2e) == 0)) {
      if (((int)DAT_8015e24a - (int)*(short *)(param_1 + 0xe)) + 0x60U < 0xc1) {
        iVar7 = 0;
        do {
          puVar4 = (u8 *)func_0x801055e4(param_1);
          if (puVar4 != (u8 *)0x0) {
            *puVar4 = 1;
            puVar4[6] = 9;
            puVar4[7] = 3;
            if (iVar7 == 0) {
              puVar4[0x25] = 0x40;
            }
            else {
              puVar4[0x25] = 0;
            }
            uVar5 = 0xfffd0000;
            if (iVar7 == 0) {
              uVar5 = 0x30000;
            }
            *(u32 *)(puVar4 + 0x14) = uVar5;
            if (iVar7 == 0) {
              sVar3 = *(short *)(param_1 + 0xe) + 8;
            }
            else {
              sVar3 = *(short *)(param_1 + 0xe) + -8;
            }
            *(short *)(puVar4 + 0xe) = sVar3;
            uVar2 = *(u16 *)(param_1 + 0x12);
            puVar4[1] = 0;
            *(u16 *)(puVar4 + 0x12) = uVar2;
            *puVar8 = puVar4;
            puVar8 = puVar8 + 1;
            *(char *)(param_1 + 0x52) = *(char *)(param_1 + 0x52) + '\x01';
          }
          iVar7 = iVar7 + 1;
        } while (iVar7 < 2);
      }
      if (*(char *)(param_1 + 0x52) != '\0') {
        uVar1 = *(u8 *)(param_1 + 2);
        *(u8 *)(param_1 + 0x56) = 8;
        *(u8 *)(param_1 + 2) = 3;
        *(u8 *)(param_1 + 0x55) = uVar1;
      }
    }
    else {
      iVar7 = 0;
      do {
        pcVar6 = (char *)*puVar8;
        if ((pcVar6 != (char *)0x0) && ((*pcVar6 == '\0' || (pcVar6[6] != '\t')))) {
          *puVar8 = 0;
          *(char *)(param_1 + 0x52) = *(char *)(param_1 + 0x52) + -1;
        }
        iVar7 = iVar7 + 1;
        puVar8 = puVar8 + 1;
      } while (iVar7 < 2);
    }
  }
  return;
}
