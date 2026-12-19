/* Assembly-guided manual reconstruction; compiler codegen pattern batch 002.
 * Identity: overlay:STAGE03:801e5f6c.
 * Apply the independently audited parent-pointer lifetime correction. Other
 * known family mismatches are intentionally preserved for diagnosis.
 */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_801049c0();
extern int FUN_80104a68();
extern int FUN_80105864();

void FUN_801e5f6c(int param_1)
{
  int parent_1;

  if (*(short *)(param_1 + 0x2e) < 0) {
    FUN_80105864();
  }
  else {
    parent_1 = *(int *)(param_1 + 0x4c);
    *(u16 *)(param_1 + 0xe) = *(u16 *)(parent_1 + 0xe);
    *(u16 *)(param_1 + 0x12) = *(u16 *)(parent_1 + 0x12);
    FUN_801049c0(param_1);
    FUN_80104a68(param_1);
  }
  return;
}
