/* Assembly-guided manual reconstruction; compiler codegen pattern batch 001.
 * Identity: overlay:STAGE05:801dec70.
 * Pattern hypothesis: the second helper consumes the original object pointer.
 * Target evidence is move a0,s0 in the call delay slot and a0-based storage;
 * the prior source omitted that argument.  Strict raw and historical
 * verification are required.
 */
#include "../easy_campaign_batch_002/mm8_easy_campaign_batch_002_types.h"

extern int FUN_801dfbcc(int object);

void FUN_801dec70(int param_1)
{
  FUN_801dfb9c();
  *(short *)(param_1 + 0x12) = *(short *)(param_1 + 0x12) + -0x20;
  FUN_801dfbcc(param_1);
  return;
}
