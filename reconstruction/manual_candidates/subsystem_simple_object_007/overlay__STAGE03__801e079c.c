/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e079c.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern int FUN_80108ed8();
extern int FUN_8012ae08();
extern u32 DAT_801b29a1;
extern u32 DAT_801e9c90;

void FUN_801e079c(u32 param_1)

{
  char *pcVar1;
  char cVar2;
  char *pcVar3;
  int iVar4;
  
  pcVar3 = &DAT_801e9c90;
  iVar4 = 0;
  do {
    cVar2 = *pcVar3;
    pcVar1 = pcVar3 + 1;
    pcVar3 = pcVar3 + 2;
    FUN_80108ed8(param_1,(int)cVar2,(int)*pcVar1);
    FUN_8012ae08(param_1,0x16);
    iVar4 = iVar4 + 1;
  } while (iVar4 * 0x1000000 >> 0x18 < 4);
  DAT_801b29a1 = 1;
  FUN_80105864(param_1);
  return;
}

