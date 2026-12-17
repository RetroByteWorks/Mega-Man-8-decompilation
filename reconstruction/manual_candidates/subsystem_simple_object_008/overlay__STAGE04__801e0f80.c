/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE04:0x801e0f80.
 * Evidence: collision; resident target 8010757c FUN_8010757c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_8010757c();
extern u32 DAT_80159fb1;

char FUN_801e0f80(int param_1)

{
  char cVar1;
  
  cVar1 = FUN_8010757c();
  if (cVar1 == '\x02') {
    *(u8 *)(param_1 + 0x24) = 0;
  }
  else {
    *(u8 *)(param_1 + 0x24) = DAT_80159fb1;
  }
  return cVar1;
}

