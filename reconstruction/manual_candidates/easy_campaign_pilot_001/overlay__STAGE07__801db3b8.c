/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE07:801db3b8.
 * Source inventory rank: 2; target instruction count: 12.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
extern void FUN_801db518();
extern void FUN_801db4a0();

void FUN_801db3b8(u32 param_1)
{
  FUN_801db518();
  FUN_801db4a0(param_1);
}
