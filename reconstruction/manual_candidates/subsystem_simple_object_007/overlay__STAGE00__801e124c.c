/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801e124c.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern int FUN_80111918();
extern u32 DAT_8015e2af;
extern u32 DAT_8015e2b9;
extern u32 DAT_801b2992;
extern u32 DAT_801b2993;
extern u32 DAT_801b29a0;

void FUN_801e124c(u32 param_1)

{
  if ((DAT_801b29a0 & 0x80) != 0) {
    FUN_80111918();
    DAT_801b2993 = 0;
    DAT_801b2992 = 0;
    DAT_8015e2af = 0;
    DAT_8015e2b9 = 0;
    DAT_801b29a0 = DAT_801b29a0 & 0x7f;
    FUN_80105864(param_1);
  }
  return;
}

