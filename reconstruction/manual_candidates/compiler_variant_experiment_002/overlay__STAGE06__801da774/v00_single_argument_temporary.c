/* Assembly-guided iterative C matching pilot 004.
 * Identity: overlay:STAGE06:801da774.
 * Evidence correction: signed-halfword-and-byte-global-widths; derived from pilot-003 raw words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE06:801da774.
 * Evidence correction: table-index-scale; previously attempted GCC 2.7.2 near match.
 * GCC 2.7.2 prior raw distance: 5 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801da774.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80105864();
extern short DAT_8015e24a;
extern byte DAT_801d2979;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801da774(int param_1)

{
    int mm8_codegen_temp;
  char cVar1;
  
  PTR_FUN_801e5768[*(byte *)(param_1 + 1)]();
  if (0x46e < DAT_8015e24a) {
    DAT_801d2979 = 2u;
  }
  cVar1 = FUN_801047c8(param_1);
  if (cVar1 == '\0') {
    mm8_codegen_temp = param_1;
    FUN_80105864(mm8_codegen_temp);
  }
  return;
}

