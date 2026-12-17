/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801ed3fc.
 * Evidence: animation; resident target 8010488c FUN_8010488c | family member overlay:STAGE08:801de7dc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010488c();
extern int FUN_8010910c();
extern u32 DAT_801d292a;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801ed3fc(int param_1)

{
  FUN_8010910c();
  *(u8 *)(param_1 + 0x46) = 1;
  *(u8 *)(param_1 + 0x50) = 0x78;
  *(short *)(param_1 + 0x12) = DAT_801d292a + 0xb4;
  FUN_8010488c(param_1,0x18);
  return;
}

