/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE0C:801e59b4.
 * Source inventory rank: 8; target instruction count: 12.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
extern void FUN_801e5b14();
extern void FUN_801e5a9c();

void FUN_801e59b4(u32 param_1)
{
  FUN_801e5b14();
  FUN_801e5a9c(param_1);
}
