/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0D:0x801dfb70.
 * Evidence: collision; resident target 8010757c FUN_8010757c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010757c();
extern u32 DAT_801f83f4;
extern u32 DAT_801f83f5;
extern u32 DAT_801f83f7;

void FUN_801dfb70(int param_1)

{
  DAT_801f83f5 = (char)((int)((uint)*(byte *)(param_1 + 0x59) - (uint)*(byte *)(param_1 + 0x5a)) >>
                       1);
  DAT_801f83f7 = -(DAT_801f83f5 + *(char *)(param_1 + 0x5a));
  *(undefined **)(param_1 + 0x3c) = &DAT_801f83f4;
  *(u8 *)(param_1 + 0x44) = 1;
  FUN_8010757c();
  return;
}

