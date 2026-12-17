/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.
 * Identity: overlay:STAGE01:801dc3f0.
 * Source inventory rank: 10; target instruction count: 14.
 * Target assembly and exact function boundary were independently reviewed.
 * Strict raw-byte, relocation, and SHA-256 verification remains required. */
#include "mm8_easy_campaign_pilot_001_types.h"
extern int func_0x80109490();

void FUN_801dc3f0(u8 *param_1)
{
  if (func_0x80109490() != 0) {
    param_1[1] = 2;
    param_1[0x50] = 2;
  }
}
