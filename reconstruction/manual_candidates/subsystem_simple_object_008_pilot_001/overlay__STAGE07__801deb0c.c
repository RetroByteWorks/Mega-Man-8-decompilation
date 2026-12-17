/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE07:801deb0c.
 * Evidence variant: unsigned-state-and-constant-materialization; preferred GCC 2.7.2 raw distance 3 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE07:0x801deb0c.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_8010488c();
extern int FUN_8010544c();

void FUN_801deb0c(int param_1)

{
  if (**(u8 **)(param_1 + 0x44) != '\0') {
    *(u8 *)(param_1 + 2) = 3;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x18) = 0xfffe0000;
    FUN_8010488c(param_1,3);
    FUN_8010544c(param_1,0x11eu);
  }
  return;
}

