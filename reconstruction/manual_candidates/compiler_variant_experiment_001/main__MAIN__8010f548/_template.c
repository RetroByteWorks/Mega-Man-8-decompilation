/* Assembly-guided manual reconstruction; reset the effect state when unmasked. */
#include "subsystem_simple_object_001__mm8_simple_object_types.h"

void FUN_8010f548(MM8EffectRecord *effect)
{
    if ((effect->flags_66 & 0x80) == 0)
    {
        effect->state_02 = 4;
        effect->state_03 = 0;
        effect->state_6d = 0;
    }
}
