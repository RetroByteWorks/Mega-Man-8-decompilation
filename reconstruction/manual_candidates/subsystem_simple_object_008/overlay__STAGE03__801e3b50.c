/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE03:0x801e3b50.
 * Evidence: collision; resident target 8010757c FUN_8010757c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010757c();
extern u32 DAT_801e9d24;
extern u32 DAT_801e9d2c;

void FUN_801e3b50(int param_1)

{
  *(undefined **)(param_1 + 0x3c) = &DAT_801e9d2c;
  *(u8 *)(param_1 + 0x44) = 1;
  FUN_8010757c();
  *(undefined **)(param_1 + 0x3c) = &DAT_801e9d24;
  *(u8 *)(param_1 + 0x44) = 10;
  return;
}

