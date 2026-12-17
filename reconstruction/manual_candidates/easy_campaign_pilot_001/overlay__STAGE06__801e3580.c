/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE06:801e3580.
 * Source inventory rank: 1; target instruction count: 12.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
extern void FUN_801e36e0();
extern void FUN_801e3668();

void FUN_801e3580(u32 param_1)
{
  FUN_801e36e0();
  FUN_801e3668(param_1);
}
