/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE0B:0x801e59fc.
 * Evidence: object_management; resident target 80105864 FUN_80105864 | resident target 80104a68 FUN_80104a68 | family member overlay:STAGE03:801e5f6c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_801049c0(int);
extern int FUN_80104a68();
extern int FUN_80105864();

void FUN_801e59fc(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    FUN_80105864();
  }
  else {
    *(u16 *)(param_1 + 0xe) = *(u16 *)(*(int *)(param_1 + 0x4c) + 0xe);
    *(u16 *)(param_1 + 0x12) = *(u16 *)(*(int *)(param_1 + 0x4c) + 0x12);
    FUN_801049c0(param_1);
    FUN_80104a68(param_1);
  }
  return;
}


