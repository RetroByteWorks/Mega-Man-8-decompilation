/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:DEMO:801d92a8.
 * Source inventory rank: 9; target instruction count: 13.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
extern void func_0x801048dc();

void FUN_801d92a8(u32 param_1)
{
  u32 value;

  value = 9;
  if (DAT_8015b064 == 0) {
    value = 8;
  }
  func_0x801048dc(param_1,0,value);
}
