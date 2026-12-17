/* Diagnosis-driven pilot; original source preserved. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e933c.
 * Evidence: object_management; resident target 80105bec FUN_80105bec | resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_801058bc();
extern int FUN_80105bec();
extern u32 DAT_801d2917;
extern short DAT_801d291c;
extern u32 DAT_801d292c;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e933c(int param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x14);
  if (iVar1 != 0) {
    *(short *)(iVar1 + 0x12) = *(short *)(iVar1 + 0x12) + -1;
  }
  if (DAT_801d291c == DAT_801d292c) {
    DAT_801d2917 = 0;
    FUN_80105bec();
    FUN_801058bc(param_1);
  }
  return;
}

