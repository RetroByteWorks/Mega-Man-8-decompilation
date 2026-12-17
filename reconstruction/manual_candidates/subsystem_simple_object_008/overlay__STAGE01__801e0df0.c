/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE01:0x801e0df0.
 * Evidence: animation; resident target 8010488c FUN_8010488c | resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();

void FUN_801e0df0(int param_1)

{
  if ((*(char *)(param_1 + 3) == '\0') && (*(char *)(param_1 + 7) == '\x01')) {
    FUN_8010488c(param_1,0x20);
    *(u8 *)(param_1 + 3) = 1;
  }
  FUN_801049c0(param_1);
  return;
}

