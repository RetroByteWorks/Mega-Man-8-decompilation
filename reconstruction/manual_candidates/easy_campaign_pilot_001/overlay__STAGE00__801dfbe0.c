/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE00:801dfbe0.
 * Source inventory rank: 16; target instruction count: 15.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
void FUN_801dfbe0(u8 *param_1)
{
  PTR_FUN_801e290c[param_1[2]](param_1,*(u32 *)(param_1 + 0x38));
}
