/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE09:0x801da2cc.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_8010544c();

void FUN_801da2cc(int param_1)

{
  *(u8 *)(param_1 + 3) = 1;
  *(u8 *)(param_1 + 0x43) = 1;
  *(u8 *)(param_1 + 0x54) = 1;
  *(u8 *)(param_1 + 0x44) = 0;
  *(u8 *)(param_1 + 0x51) = 0x40;
  FUN_8010488c(param_1,0xf);
  FUN_8010544c(param_1,0x191);
  FUN_8010544c(param_1,0x196);
  return;
}

