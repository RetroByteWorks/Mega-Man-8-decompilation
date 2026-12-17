/* Assembly-guided manual reconstruction; enter the active effect state. */
#include "subsystem_simple_object_001__mm8_simple_object_types.h"

void FUN_8010f508(MM8EffectRecord *effect)
{
    u16 flags;

    flags = effect->flags_66;
    if ((flags & 0x80) != 0)
    {
        flags = effect->flags_5c;
        if ((flags & 0x60) != 0)
        {
            effect->state_02 = 3U;
            effect->state_03 = 0;
            effect->state_6d = 0;
            effect->state_8a = 0;
        }
    }
}
