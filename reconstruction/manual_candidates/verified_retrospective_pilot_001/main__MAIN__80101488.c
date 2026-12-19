/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x80101488.
 * Mechanism: independent global latch and byte reset sequence.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

extern volatile u8 DAT_80170338;
extern volatile u8 DAT_80170339;
extern volatile u8 DAT_8017033a;
extern volatile u8 DAT_801b2993;
extern volatile u16 DAT_801b2958;

void FUN_80101488(void)
{
    if ((DAT_80170338 == 0U) && (DAT_801b2993 == 0U) &&
        ((DAT_801b2958 & 0x800U) != 0U)) {
        DAT_80170338 = 1;
        DAT_80170339 = 0;
        DAT_8017033a = 0;
    }
}
