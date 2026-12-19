/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x8010f300.
 * Mechanism: independent object flag test and signed velocity update.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

void FUN_8010f300(s32 object)
{
    u16 flags;
    s32 velocity;

    flags = *(u16 *)(object + 0x58);
    *(s32 *)(object + 0x1c) = 0;
    if ((flags & 0x8000U) == 0U) {
        velocity = 0x10000;
        if ((flags & 0x2000U) == 0U) {
            *(s32 *)(object + 0x14) = 0;
            return;
        }
    } else {
        velocity = (s32)0xfffe0000U;
    }
    *(s32 *)(object + 0x14) = velocity | (s32)0x8000;
}
