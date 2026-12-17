/* Assembly-guided manual reconstruction; EASY calibration 002.
 * Identity: overlay:STAGE02:801e76f8.
 * Evidence: 26-instruction no-call flag query with five independently
 * resolved byte globals and a byte return value.
 */
#include "mm8_easy_campaign_calibration_002_types.h"

byte FUN_801e76f8(void)
{
    byte bVar1;

    bVar1 = 0;
    if (((DAT_8015e27f == '\0') && (DAT_8015e2a3 == '\0')) &&
        (DAT_8015e2b6 == '\0') && (DAT_8015e2bb == '\0')) {
        bVar1 = DAT_8015e26f >> 7;
    }
    return bVar1;
}
