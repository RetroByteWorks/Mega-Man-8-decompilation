/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: main:MAIN:800fc11c.
 * Dynamic queue rank: 21; target instructions: 16.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_002_types.h"

u8 FUN_800fc11c(int param_1)

{
  int iVar1;
  
  do {
    iVar1 = CdControlB('\x01',(u_char *)0x0,(u_char *)(param_1 + 4));
  } while (iVar1 == 0);
  return *(u8 *)(param_1 + 4);
}
