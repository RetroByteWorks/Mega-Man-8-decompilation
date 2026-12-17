/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801e74d8.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801058bc();
extern int FUN_80108ed8();
extern int FUN_8012a5fc();

void FUN_801e74d8(u32 param_1)

{
  FUN_80108ed8(param_1,0x10,0);
  FUN_80108ed8(param_1,0xfffffff0,0);
  FUN_8012a5fc(param_1,0);
  FUN_801058bc(param_1);
  return;
}

