/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0B:0x801e279c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();

void FUN_801e279c(int param_1)

{
  FUN_801049c0();
  if ((*(short *)(param_1 + 0x2e) < 0) && (*(char *)(param_1 + 0x31) == '\x01')) {
    FUN_8010488c(param_1,1);
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

