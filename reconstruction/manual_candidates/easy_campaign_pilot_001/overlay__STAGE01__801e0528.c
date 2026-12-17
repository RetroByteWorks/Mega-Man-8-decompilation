/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE01:801e0528.
 * Source inventory rank: 18; target instruction count: 15.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
void FUN_801e0528(u8 *param_1)
{
  param_1[0x51] = 0;
  PTR_FUN_801e6ba8[param_1[3]]();
}
