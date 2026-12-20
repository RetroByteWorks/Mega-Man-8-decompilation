/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE0D:0x801e76c4.
 * Evidence: animation; resident target 8010488c FUN_8010488c | family member overlay:STAGE02:801de210.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);
extern int FUN_801e8ff4();

void FUN_801e76c4(int param_1)

{
  FUN_801e8ff4();
  if (*(char *)(param_1 + 3) != '\0') {
    FUN_8010488c(param_1,0x17);
    *(u8 *)(param_1 + 2) = 5;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}


