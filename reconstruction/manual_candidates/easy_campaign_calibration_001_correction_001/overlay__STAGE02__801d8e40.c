/* Assembly-guided manual correction; EASY calibration 001 correction 001.
 * Identity: overlay:STAGE02:801d8e40.
 * Correction evidence: derive the record pointer from the scan pointer so
 * the target's base+0x52 relationship is explicit in the C model.
 */
#include "mm8_easy_campaign_calibration_001_correction_001_types.h"

int FUN_801d8e40(void)
{
    char cVar1;
    byte *pbVar2;
    char *pcVar3;
    int iVar4;

    pcVar3 = (char *)&DAT_8015b174;
    iVar4 = 0;
    pbVar2 = (byte *)(pcVar3 + 0x52);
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
