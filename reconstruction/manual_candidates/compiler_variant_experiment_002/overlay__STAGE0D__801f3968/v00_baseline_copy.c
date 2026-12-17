/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE0D:801f3968.
 * Source inventory rank: 13; target instruction count: 14.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "easy_campaign_pilot_001__mm8_easy_campaign_pilot_001_types.h"
extern int FUN_801f3f38();

void FUN_801f3968(u8 *param_1)
{
  if (FUN_801f3f38() != 0) {
    param_1[2] = 2;
    param_1[3] = 0;
  }
}
