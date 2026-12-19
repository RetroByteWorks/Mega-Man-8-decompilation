/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x8010bbe4.
 * Mechanism: signed byte scale and three-global state update.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

extern volatile s8 DAT_801b299b;
extern volatile s8 DAT_801b299c;
extern volatile s8 DAT_801b299d;
extern volatile u8 DAT_8016ca90;

void FUN_8010bbe4(s32 value)
{
    s32 signed_value;
    s8 result;

    signed_value = (s32)(s8)value;
    if (signed_value == 0) {
        result = (s8)-0x80;
    } else if (signed_value < 0) {
        result = (s8)((signed_value << 2) - 0x80);
    } else {
        result = (s8)(((value - 1) << 2) - 0x80);
    }
    DAT_801b299b = result;
    DAT_801b299c = result;
    DAT_801b299d = result;
    DAT_8016ca90 = 1;
}
