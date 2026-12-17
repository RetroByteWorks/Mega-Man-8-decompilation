/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0C:0x801e5870.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | resident target 8010488c FUN_8010488c | family member overlay:STAGE06:801e343c | family member overlay:STAGE07:801db274 | family member overlay:STAGE0B:801dfec4.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();
extern int FUN_801e5a9c();

void FUN_801e5870(int param_1)

{
  FUN_801049c0();
  *(char *)(param_1 + 0x50) = *(char *)(param_1 + 0x50) + -1;
  if (*(char *)(param_1 + 0x50) == '\0') {
    *(u8 *)(param_1 + 1) = 3;
    FUN_8010488c(param_1,2);
  }
  FUN_801e5a9c(param_1);
  return;
}

