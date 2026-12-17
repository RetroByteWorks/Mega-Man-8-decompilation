/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0D:0x801ef934.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | family member overlay:STAGE05:801e1698.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "subsystem_simple_object_008__mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_80106214();

void FUN_801ef934(int param_1)

{
    int mm8_codegen_temp;
  char cVar1;
  
  FUN_801049c0();
  mm8_codegen_temp = param_1;
  FUN_80106214(mm8_codegen_temp);
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 4) = 0;
    *(u8 *)(param_1 + 0x50) = 2;
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  }
  return;
}

