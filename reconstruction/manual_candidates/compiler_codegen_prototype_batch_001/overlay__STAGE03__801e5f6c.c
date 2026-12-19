/* Assembly-guided manual reconstruction; compiler codegen prototype batch 001.
 * Identity: overlay:STAGE03:801e5f6c.
 * Evidence: the target makes FUN_80105864 an explicit no-argument call and
 * passes param_1 explicitly to the two object helpers. Parent-pointer reuse
 * from batch 002 is retained; strict historical verification is required.
 */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern void FUN_80105864(void);
extern int FUN_801049c0(int object);
extern int FUN_80104a68(int object);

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
