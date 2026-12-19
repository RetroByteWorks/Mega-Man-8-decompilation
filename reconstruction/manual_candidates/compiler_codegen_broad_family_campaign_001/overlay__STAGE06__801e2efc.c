/* Assembly-guided manual reconstruction; broad family campaign 001.
 * Identity: overlay:STAGE06:0x801e2efc.
 * Family: F0197; mechanism: recurring-animation-movement-state-machine.
 * Source semantics are supported by the original target disassembly,
 * normalized field access, helper calls, and repeated family evidence.
 * This is one source model, not a speculative compiler variant. */
#include "mm8_broad_family_campaign_001_types.h"

/* External targets and data remain read-only evidence. */
extern u32 DAT_8015e23c;
extern int func_0x801049c0();
extern int func_0x80104c58();
extern int func_0x80105864();
extern int func_0x80106214();
extern int func_0x801072a0();
extern int func_0x801076cc();
extern int func_0x80108e84();
extern int func_0x8012a5fc();

void FUN_801e2efc(int param_1)

{
  char cVar1;
  int iVar2;
  
  cVar1 = *(char *)(param_1 + 0x54);
  *(char *)(param_1 + 0x54) = cVar1 + -1;
  if (cVar1 == '\0') {
    func_0x801072a0();
    func_0x80108e84(param_1);
    func_0x8012a5fc(param_1,0);
    func_0x80105864(param_1);
    return;
  }
  func_0x80104c58(param_1);
  iVar2 = func_0x801076cc(&DAT_8015e23c,param_1);
  if (iVar2 != 0) {
    *(u32 *)(param_1 + 0x14) = 0;
  }
  if (*(int *)(param_1 + 0x18) < -0x60000) {
    *(u32 *)(param_1 + 0x18) = 0xfffa0000;
    *(u32 *)(param_1 + 0x20) = 0;
  }
  func_0x80106214(param_1);
  if (((*(u8 *)(param_1 + 0x33) & 0x40) != 0) && (0 < *(int *)(param_1 + 0x18))) {
    *(int *)(param_1 + 0x18) = -*(int *)(param_1 + 0x18);
  }
  if ((*(u8 *)(param_1 + 0x33) & 0x80) == 0) {
    if ((*(u8 *)(param_1 + 0x33) & 0x30) == 0) goto LAB_801e3014;
    iVar2 = -*(int *)(param_1 + 0x14);
  }
  else {
    if (-1 < *(int *)(param_1 + 0x18)) goto LAB_801e3014;
    *(int *)(param_1 + 0x18) = -(*(int *)(param_1 + 0x18) >> 1);
    *(u32 *)(param_1 + 0x20) = 0x4000;
    iVar2 = *(int *)(param_1 + 0x14) >> 1;
  }
  *(int *)(param_1 + 0x14) = iVar2;
LAB_801e3014:
  func_0x801049c0(param_1);
  return;
}
