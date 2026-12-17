/* Assembly-guided manual reconstruction; EASY calibration 001.
 * Identity: overlay:STAGE05:801da380.
 * Evidence: 18-instruction bounded byte search with a verified function
 * boundary and no calls; strict raw verification is required.
 */
#include "mm8_easy_campaign_calibration_001_types.h"

char *FUN_801da380(void)
{
    byte *pbVar1;
    char *pcVar2;
    int iVar3;

    iVar3 = 0;
    pcVar2 = (char *)&DAT_801b1eec;
    pbVar1 = &DAT_801b1ef3;
    while (((*pcVar2 == '\0' || (1 < pbVar1[-1] - 0x20)) ||
             ((*pbVar1 & 0xf0) == 0))) {
        pbVar1 = pbVar1 + 0x50;
        iVar3 = iVar3 + 1;
        pcVar2 = pcVar2 + 0x50;
        if (0x1f < iVar3) {
            return (char *)0;
        }
    }
    return pcVar2;
}
