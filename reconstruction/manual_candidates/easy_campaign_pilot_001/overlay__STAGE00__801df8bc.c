/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE00:801df8bc.
 * Source inventory rank: 15; target instruction count: 15.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
void FUN_801df8bc(u8 *param_1)
{
  PTR_FUN_801e2900[param_1[2]](param_1,*(u32 *)(param_1 + 0x38));
}
