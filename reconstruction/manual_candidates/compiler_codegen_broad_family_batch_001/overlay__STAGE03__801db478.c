/* Assembly-guided manual reconstruction; broad family batch 001.
 * Identity: overlay:STAGE03:801db478.
 * Evidence: F0210 structural twin; target uses an unsigned byte countdown,
 * one shared return path, a stage-local no-argument helper, a stage-local
 * movement helper, and resident FUN_801049c0(param_1).
 */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_801dadc0(void);
extern int FUN_801db560(int object);
extern int FUN_801049c0(int object);

void FUN_801db478(int param_1)
{
  int counter;
  int delta;

  counter = *(byte *)(param_1 + 0x50) - 1;
  *(byte *)(param_1 + 0x50) = counter;
  if ((counter & 0xff) == 0) {
    FUN_801dadc0();
    delta = FUN_801db560(param_1);
    *(int *)(param_1 + 0x54) = delta;
    *(int *)(param_1 + 0x10) = *(int *)(param_1 + 0x10) + delta;
  }
  FUN_801049c0(param_1);
  return;
}
