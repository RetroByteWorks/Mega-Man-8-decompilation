/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE0B:801e52dc.
 * Evidence variant: unsigned-constant-materialization; preferred GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0B:0x801e52dc.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | family member overlay:STAGE03:801e584c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_801119e0();
extern int FUN_801e60c4();

void FUN_801e52dc(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2eu) < 0) {
    *(u8 *)(param_1 + 1) = 3;
    *(u8 *)(param_1 + 2) = 0;
    FUN_801119e0(*(short *)(param_1 + 0xe) + -8,0x40u);
    FUN_801e60c4(param_1);
  }
  return;
}

