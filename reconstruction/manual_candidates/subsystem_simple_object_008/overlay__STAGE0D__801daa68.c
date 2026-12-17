/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0D:0x801daa68.
 * Evidence: animation; resident target 8010488c FUN_8010488c | family member overlay:STAGE01:801e0928.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_8010544c();

void FUN_801daa68(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 0x51) = 6;
    FUN_8010488c(param_1,0xf);
    FUN_8010544c(param_1,0xc5);
    *(u8 *)(param_1 + 0x50) = 0x78;
    *(u8 *)(param_1 + 0x43) = 0;
    *(u8 *)(param_1 + 3) = 3;
  }
  return;
}

