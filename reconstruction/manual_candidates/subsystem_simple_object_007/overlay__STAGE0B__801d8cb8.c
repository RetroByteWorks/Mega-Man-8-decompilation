/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0B:0x801d8cb8.
 * Evidence: object_management; resident target 801058bc FUN_801058bc | family member overlay:STAGE02:801d8c34 | family member overlay:STAGE04:801d8be4.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801058bc();

void FUN_801d8cb8(int param_1)

{
  char cVar1;
  char *pcVar2;
  
  pcVar2 = *(char **)(param_1 + 0x54);
  if ((((pcVar2 != (char *)0x0) && (*pcVar2 != '\0')) &&
      ((*(uint *)(pcVar2 + 4) & 0xffff0000) == 0x1080000)) &&
     (cVar1 = pcVar2[0x52], pcVar2[0x52] = cVar1 - 1U, (int)((uint)(byte)(cVar1 - 1U) << 0x18) < 0))
  {
    pcVar2[0x52] = '\0';
  }
  FUN_801058bc();
  return;
}

