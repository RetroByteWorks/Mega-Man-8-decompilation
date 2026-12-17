/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE0D:801ef934.
 * Evidence variant: unsigned-state-and-constant-materialization; preferred GCC 2.7.2 raw distance 1 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0D:0x801ef934.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | family member overlay:STAGE05:801e1698.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_80106214();

void FUN_801ef934(int param_1)

{
  u8 cVar1;
  
  FUN_801049c0();
  FUN_80106214(param_1);
  cVar1 = *(u8 *)(param_1 + 0x50) + -1;
  *(u8 *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 4) = 0;
    *(u8 *)(param_1 + 0x50) = 2;
    *(u8 *)(param_1 + 3) = *(u8 *)(param_1 + 3) + 1u;
  }
  return;
}

