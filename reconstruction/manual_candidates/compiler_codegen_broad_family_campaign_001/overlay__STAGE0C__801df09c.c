/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE0C:0x801df09c.
 * Family: F0195; mechanism: recurring-animation-direction-and-state-update.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern u32 DAT_8015e24a;
extern int func_0x8010488c();
extern int func_0x80104d68();

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

u32 FUN_801df09c(int param_1)

{
  uint uVar1;
  u32 uVar2;
  int iVar3;
  
  uVar1 = func_0x80104d68();
  if ((uVar1 & 3) == 3) {
    *(u8 *)(param_1 + 2) = 3;
    *(u32 *)(param_1 + 0x18) = 0x60000;
    *(u8 *)(param_1 + 3) = 0;
    *(u32 *)(param_1 + 0x20) = 0x4000;
    func_0x8010488c(param_1,2);
    uVar2 = 0;
    *(u8 *)(param_1 + 0x43) = 1;
  }
  else {
    if (DAT_8015e24a < *(short *)(param_1 + 0xe)) {
      if ((*(u8 *)(param_1 + 0x25) & 0x40) != 0) {
        return 0;
      }
    }
    else if ((*(u8 *)(param_1 + 0x25) & 0x40) == 0) {
      return 0;
    }
    iVar3 = (int)DAT_8015e24a - (int)*(short *)(param_1 + 0xe);
    if (iVar3 < 0) {
      iVar3 = -iVar3;
    }
    if ((short)iVar3 < 0x79) {
      if (((short)iVar3 < 0x50) || (uVar1 = func_0x80104d68(param_1), (uVar1 & 1) == 0)) {
        *(u8 *)(param_1 + 2) = 5;
        uVar2 = 8;
      }
      else {
        *(u8 *)(param_1 + 2) = 4;
        uVar2 = 0xc;
      }
    }
    else {
      *(u8 *)(param_1 + 2) = 4;
      uVar2 = 0xc;
    }
    func_0x8010488c(param_1,uVar2);
    uVar2 = 1;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return uVar2;
}
