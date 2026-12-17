/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE0C:801e99e0.
 * Evidence variant: unsigned-state-and-constant-materialization; preferred GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0C:0x801e99e0.
 * Evidence: animation; resident target 8010488c FUN_8010488c | resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();

void FUN_801e99e0(int param_1)

{
  if (*(u8 *)(param_1 + 3) == '\0') {
    FUN_8010488c(param_1,1);
    *(u8 *)(param_1 + 3) = *(u8 *)(param_1 + 3) + 1u;
  }
  else {
    FUN_801049c0(param_1);
  }
  return;
}

