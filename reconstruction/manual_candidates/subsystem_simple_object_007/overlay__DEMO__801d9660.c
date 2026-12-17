/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:DEMO:0x801d9660.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern u32 DAT_801cf848;

void FUN_801d9660(void)

{
  char *pcVar1;
  
  pcVar1 = &DAT_801cf848;
  do {
    if (*pcVar1 != '\0') {
      FUN_80105864(pcVar1);
    }
    pcVar1 = pcVar1 + 0x40;
  } while (pcVar1 < (char *)0x801d1848);
  return;
}

