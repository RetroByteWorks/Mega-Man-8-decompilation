/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE0D:0x801f49c0.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_801049c0(int);
extern int FUN_801f4dd4();
extern u32 DAT_801c73e8;

void FUN_801f49c0(int param_1)

{
  FUN_801f4dd4();
  FUN_801049c0(param_1);
  if (DAT_801c73e8 == '\0') {
    *(u8 *)(param_1 + 1) = 3;
    *(u32 *)(param_1 + 0x14) = 0x60000;
  }
  return;
}


