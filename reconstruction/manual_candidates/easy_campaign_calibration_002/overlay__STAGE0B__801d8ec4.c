/* Assembly-guided manual reconstruction; EASY calibration 002.
 * Identity: overlay:STAGE0B:801d8ec4.
 * Evidence: third independently bounded 28-instruction sibling of the
 * calibration-001 byte-scan pair; overlay identity remains distinct.
 */
#include "mm8_easy_campaign_calibration_002_types.h"

int FUN_801d8ec4(void)
{
    char cVar1;
    byte *pbVar2;
    char *pcVar3;
    int iVar4;

    pcVar3 = (char *)&DAT_8015b174;
    iVar4 = 0;
    pbVar2 = &DAT_8015b174 + 0x52;
    do {
        cVar1 = *pcVar3;
        pcVar3 = pcVar3 + 0x60;
        if ((cVar1 == '\x01') &&
            (((*(u32 *)(pbVar2 - 0x4e)) & 0xffff0000U) == 0x01080000U)) {
            iVar4 = iVar4 + (u32)*pbVar2;
        }
        pbVar2 = pbVar2 + 0x60;
    } while (pcVar3 < (char *)&DAT_8015c974);
    return iVar4;
}
