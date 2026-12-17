/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE02:801dce44.
 * Dynamic queue rank: 36; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

void FUN_801dce44(int param_1)

{
  char cVar1;
  
  cVar1 = *(char *)(param_1 + 0x58);
  *(char *)(param_1 + 0x58) = cVar1 + -1;
  if (cVar1 == '\0') {
    func_0x80108e84();
    func_0x8012a5fc(param_1,0);
    func_0x80105864(param_1);
  }
  return;
}
