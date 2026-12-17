/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE07:0x801deefc.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_800fd100();
extern int FUN_8010488c();
extern int FUN_801049c0();

void FUN_801deefc(int param_1)

{
  FUN_801049c0();
  *(char *)(param_1 + 0x38) = *(char *)(param_1 + 0x38) + -1;
  if (*(char *)(param_1 + 0x38) == '\0') {
    *(u8 *)(param_1 + 1) = 4;
    FUN_8010488c(param_1,0);
    FUN_800fd100(0x119);
  }
  return;
}

