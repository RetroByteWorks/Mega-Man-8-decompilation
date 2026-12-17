/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0D:0x801df290.
 * Evidence: collision; resident target 8010757c FUN_8010757c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010757c();
extern u32 DAT_801f82e8;
extern u32 DAT_801f82f0;

void FUN_801df290(int param_1)

{
  *(undefined **)(param_1 + 0x3c) = &DAT_801f82f0;
  *(u8 *)(param_1 + 0x44) = 1;
  FUN_8010757c();
  *(undefined **)(param_1 + 0x3c) = &DAT_801f82e8;
  *(u8 *)(param_1 + 0x44) = 10;
  return;
}

