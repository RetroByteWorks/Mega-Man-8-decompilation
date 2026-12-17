/* Assembly-guided manual correction; EASY calibration 001 correction 002.
 * Identity: overlay:STAGE05:801da380.
 * Correction evidence: retain the target's explicit 32-entry counter and
 * bottom-of-loop limit instead of allowing a modern compiler to replace it
 * with an end-pointer comparison.
 */
#include "mm8_easy_campaign_calibration_001_correction_002_types.h"

char *FUN_801da380(void)
{
    byte *pbVar1;
    char *pcVar2;
    int iVar3;

    iVar3 = 0;
    pcVar2 = (char *)&DAT_801b1eec;
    pbVar1 = &DAT_801b1ef3;
    for (;;) {
        if (((*pcVar2 == '\0' || (1 < pbVar1[-1] - 0x20)) ||
             ((*pbVar1 & 0xf0) == 0))) {
            pbVar1 = pbVar1 + 0x50;
            pcVar2 = pcVar2 + 0x50;
            iVar3 = iVar3 + 1;
            if (0x1f < iVar3) {
                return (char *)0;
            }
        } else {
            return pcVar2;
        }
    }
}
