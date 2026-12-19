/* Assembly-guided manual reconstruction; compiler codegen prototype batch 001.
 * Identity: overlay:STAGE03:801e77f4.
 * Evidence: target branch fall-through calls FUN_80104a68 and the alternate
 * path calls FUN_80105864; all object helpers receive param_1 explicitly.
 */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern void FUN_801e78e8(void);
extern int FUN_801049c0(int object);
extern int FUN_80104a68(int object);
extern int FUN_80105864(int object);

void FUN_801e77f4(int param_1)
{
  FUN_801e78e8();
  FUN_801049c0(param_1);
  if (**(char **)(param_1 + 0x44) != '\0') {
    FUN_80104a68(param_1);
  }
  else {
    FUN_80105864(param_1);
  }
  return;
}
