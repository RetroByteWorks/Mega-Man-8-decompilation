/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE0D:801d9cf8.
 * Source inventory rank: 19; target instruction count: 15.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
void FUN_801d9cf8(u8 *param_1)
{
  param_1[0x51] = 0;
  PTR_FUN_801f81d8[param_1[3]]();
}
