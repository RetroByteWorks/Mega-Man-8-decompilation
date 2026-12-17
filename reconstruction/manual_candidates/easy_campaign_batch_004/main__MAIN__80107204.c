/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: main:MAIN:80107204.
 * Dynamic queue rank: 3; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

u8 FUN_80107204(short param_1,short param_2)

{
  uint uVar1;
  
  uVar1 = FUN_8010724c((int)param_1,(int)param_2);
  return (&DAT_8015ea8b)[(uVar1 & 0xfff) * 4] & 0x3f;
}
