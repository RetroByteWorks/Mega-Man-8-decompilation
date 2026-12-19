/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE04:0x801e4c74.
 * Family: F0421; mechanism: recurring-animation-movement-collision-state-machine.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern u32 DAT_8015e24e;
extern int FUN_801e4f8c();
extern int func_0x801048dc();
extern int func_0x801049c0();
extern int func_0x80104c34();
extern int func_0x80104c58();
extern int func_0x80106214();

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e4c74(int param_1)

{
  char cVar1;
  u8 uVar2;
  int iVar3;
  u8 bVar4;
  
  bVar4 = *(u8 *)(param_1 + 2);
  if (bVar4 == 1) {
    func_0x80104c58(param_1);
    func_0x80106214(param_1);
    if (*(int *)(param_1 + 0x18) < -0x60000) {
      *(u32 *)(param_1 + 0x18) = 0xfffa0000;
      *(u32 *)(param_1 + 0x20) = 0;
    }
    if ((*(u8 *)(param_1 + 0x33) & 0x80) != 0) {
      if (*(char *)(param_1 + 3) == '\0') {
        *(u32 *)(param_1 + 0x20) = 0x4000;
        *(u8 *)(param_1 + 3) = 1;
        *(int *)(param_1 + 0x18) = -(*(int *)(param_1 + 0x18) >> 1);
      }
      else {
        *(u8 *)(param_1 + 0x50) = 8;
        *(u8 *)(param_1 + 2) = 2;
        *(u32 *)(param_1 + 0x18) = 0;
        *(u32 *)(param_1 + 0x20) = 0;
        *(u8 *)(param_1 + 4) = 1;
      }
    }
    if (*(char *)(param_1 + 0x52) == '\0') {
      return;
    }
    *(u8 *)(param_1 + 0x50) = 0x40;
    return;
  }
  if (bVar4 < 2) {
    if (bVar4 != 0) {
      return;
    }
    iVar3 = 0x10000;
    if ((ushort)((*(short *)(param_1 + 0x12) - DAT_8015e24e) - 1U) < 0x1f) {
      iVar3 = 0x30000;
    }
    if (*(char *)(param_1 + 0x51) == '\0') {
      *(int *)(param_1 + 0x14) = -iVar3;
    }
    else {
      *(int *)(param_1 + 0x14) = iVar3;
    }
    func_0x80104c34(param_1);
    func_0x80106214(param_1);
    if (*(char *)(param_1 + 0x52) != '\0') {
      *(u8 *)(param_1 + 0x50) = 0x40;
      func_0x801048dc(param_1,*(char *)(param_1 + 0x51) + '\x02',*(u8 *)(param_1 + 0x32) & 0xf);
      *(u8 *)(param_1 + 2) = 2;
      *(u8 *)(param_1 + 4) = 1;
      return;
    }
    if ((*(u8 *)(param_1 + 0x33) & 0x80) != 0) {
      iVar3 = FUN_801e4f8c(param_1);
      if ((iVar3 != 0) || ((*(u8 *)(param_1 + 0x33) & 0x30) != 0)) {
        *(u8 *)(param_1 + 0x50) = 8;
        func_0x801048dc(param_1,*(char *)(param_1 + 0x51) + '\x02',*(u8 *)(param_1 + 0x32) & 0xf);
        *(u8 *)(param_1 + 2) = 2;
        *(u8 *)(param_1 + 4) = 0;
        return;
      }
      func_0x801049c0(param_1);
      iVar3 = *(int *)(param_1 + 0x14);
      if (iVar3 < 0) {
        iVar3 = -iVar3;
      }
      if (iVar3 == 0x30000) {
        func_0x801049c0(param_1);
        return;
      }
      return;
    }
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x18) = 0;
    *(u32 *)(param_1 + 0x20) = 0x4000;
    func_0x801048dc(param_1,*(char *)(param_1 + 0x51) + '\x02',*(u8 *)(param_1 + 0x32) & 0xf);
  }
  else {
    if (bVar4 != 2) {
      return;
    }
    func_0x80106214(param_1);
    if ((*(u8 *)(param_1 + 0x33) & 0x80) != 0) {
      if (*(char *)(param_1 + 0x52) != '\0') {
        *(u8 *)(param_1 + 0x50) = 0x40;
      }
      cVar1 = *(char *)(param_1 + 0x50);
      *(char *)(param_1 + 0x50) = cVar1 + -1;
      if (cVar1 != '\0') {
        return;
      }
      if (*(char *)(param_1 + 4) == '\0') {
        *(u8 *)(param_1 + 0x51) = *(u8 *)(param_1 + 0x51) ^ 1;
        uVar2 = *(u8 *)(param_1 + 0x51);
        bVar4 = *(u8 *)(param_1 + 0x32) >> 4;
      }
      else {
        uVar2 = *(u8 *)(param_1 + 0x51);
        bVar4 = *(u8 *)(param_1 + 0x32) & 0xf;
      }
      func_0x801048dc(param_1,uVar2,bVar4);
      *(u8 *)(param_1 + 2) = 0;
      return;
    }
    *(u32 *)(param_1 + 0x20) = 0x4000;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x18) = 0;
  }
  *(u8 *)(param_1 + 2) = 1;
  *(u8 *)(param_1 + 3) = 0;
  return;
}
