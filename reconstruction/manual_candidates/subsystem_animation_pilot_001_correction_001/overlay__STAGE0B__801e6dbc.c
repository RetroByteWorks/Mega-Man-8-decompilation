/* Assembly-guided manual reconstruction; animation pilot 001 contract correction.
 * Identity: overlay:STAGE0B:0x801e6dbc.
 * Evidence: object_management; resident target 80105864 FUN_80105864 | resident target 80104a68 FUN_80104a68 | family member overlay:STAGE03:801e732c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_801049c0(int);
extern int FUN_80104a68();
extern int FUN_80105864();
extern int FUN_801e6fb0();

void FUN_801e6dbc(u32 param_1)

{
  int iVar1;
  
  iVar1 = FUN_801e6fb0();
  if (iVar1 == 0) {
    FUN_80105864(param_1);
  }
  else {
    FUN_801049c0(param_1);
    FUN_80104a68(param_1);
  }
  return;
}


