/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE07:0x801deb0c.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_8010544c();

void FUN_801deb0c(int param_1)

{
  if (**(char **)(param_1 + 0x44) != '\0') {
    *(u8 *)(param_1 + 2) = 3;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x18) = 0xfffe0000;
    FUN_8010488c(param_1,3);
    FUN_8010544c(param_1,0x11e);
  }
  return;
}

