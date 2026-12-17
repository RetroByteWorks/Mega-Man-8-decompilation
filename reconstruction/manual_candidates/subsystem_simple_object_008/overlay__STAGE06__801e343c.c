/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE06:0x801e343c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();
extern int FUN_801e3668();

void FUN_801e343c(int param_1)

{
  FUN_801049c0();
  *(char *)(param_1 + 0x50) = *(char *)(param_1 + 0x50) + -1;
  if (*(char *)(param_1 + 0x50) == '\0') {
    *(u8 *)(param_1 + 1) = 3;
    FUN_8010488c(param_1,2);
  }
  FUN_801e3668(param_1);
  return;
}

