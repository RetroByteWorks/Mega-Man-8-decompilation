/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE0A:801df308.
 * Source inventory rank: 6; target instruction count: 12.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
extern void FUN_801df50c();
extern void FUN_801df69c();

void FUN_801df308(u32 param_1)
{
  FUN_801df50c();
  FUN_801df69c(param_1);
}
