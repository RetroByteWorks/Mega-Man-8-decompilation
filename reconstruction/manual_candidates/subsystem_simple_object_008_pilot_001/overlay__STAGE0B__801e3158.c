/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE0B:801e3158.
 * Evidence variant: unsigned-state-and-constant-materialization; preferred GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0B:0x801e3158.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();

void FUN_801e3158(int param_1)

{
  FUN_801049c0();
  if ((*(short *)(param_1 + 0x2eu) < 0) && (*(u8 *)(param_1 + 0x31) == 1u)) {
    FUN_8010488c(param_1,0x12u);
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

