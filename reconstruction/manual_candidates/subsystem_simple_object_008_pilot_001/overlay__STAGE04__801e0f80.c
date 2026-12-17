/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE04:801e0f80.
 * Evidence variant: early-return-control-flow; preferred GCC 2.7.2 raw distance 3 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE04:0x801e0f80.
 * Evidence: collision; resident target 8010757c FUN_8010757c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_8010757c();
extern u32 DAT_80159fb1;

u8 FUN_801e0f80(int param_1)

{
  u8 cVar1;
  
  cVar1 = FUN_8010757c();
  if (cVar1 == 2u) {
    *(u8 *)(param_1 + 0x24) = 0u;
    return cVar1;
  }
  *(u8 *)(param_1 + 0x24) = (u8)DAT_80159fb1;
  return cVar1;
}

