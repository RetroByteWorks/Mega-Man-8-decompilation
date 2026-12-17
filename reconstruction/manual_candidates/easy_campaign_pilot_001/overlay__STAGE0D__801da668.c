/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE0D:801da668.
 * Source inventory rank: 20; target instruction count: 15.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
void FUN_801da668(u8 *param_1)
{
  param_1[0x51] = 0;
  PTR_FUN_801f8208[param_1[3]]();
}
