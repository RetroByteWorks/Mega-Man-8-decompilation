/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE0D:801ecdd0.
 * Evidence variant: unsigned-state-and-constant-materialization; preferred GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0D:0x801ecdd0.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | resident target 8010488c FUN_8010488c | family member overlay:STAGE08:801de1b0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_801049c0();
extern int FUN_80106214();

void FUN_801ecdd0(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2eu) < 0) {
    *(u8 *)(param_1 + 0x43) = 1;
    FUN_8010488c(param_1,2);
    *(u8 *)(param_1 + 4) = 0;
    *(u8 *)(param_1 + 3) = *(u8 *)(param_1 + 3) + 1u;
  }
  FUN_80106214(param_1);
  return;
}

