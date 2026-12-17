/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE0B:801e0008.
 * Source inventory rank: 7; target instruction count: 12.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
extern void FUN_801e0168();
extern void FUN_801e00f0();

void FUN_801e0008(u32 param_1)
{
  FUN_801e0168();
  FUN_801e00f0(param_1);
}
