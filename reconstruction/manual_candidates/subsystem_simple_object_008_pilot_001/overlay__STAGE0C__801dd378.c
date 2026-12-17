/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE0C:801dd378.
 * Evidence variant: unsigned-constant-materialization; preferred GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0C:0x801dd378.
 * Evidence: environmental_effect; resident target 80105770 FUN_80105770 | family member overlay:STAGE07:801da440.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_80105770();

void FUN_801dd378(int param_1)

{
  u8 *puVar1;
  u32 uVar2;
  
  puVar1 = (u8 *)FUN_80105770();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x2eu;
    puVar1[7] = 0;
    *(u32 *)(puVar1 + 0xc) = *(u32 *)(param_1 + 0xc);
    uVar2 = *(u32 *)(param_1 + 0x10);
    *(int *)(puVar1 + 0x38) = param_1;
    *(u32 *)(puVar1 + 0x10) = uVar2;
  }
  return;
}

