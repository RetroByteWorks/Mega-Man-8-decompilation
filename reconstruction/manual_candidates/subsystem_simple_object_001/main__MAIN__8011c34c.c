/* Assembly-guided manual reconstruction; advance the phase-dependent vertical coordinate. */
#include "mm8_simple_object_types.h"

void FUN_8011c34c(MM8PhaseRecord *object)
{
    u8 phase;
    u16 offset;

    phase = (u8)(object->phase_54 + 1);
    object->phase_54 = phase;
    offset = (u16)(phase >> 1);
    if ((phase & 0x10) != 0)
        offset = (u16)(8 - (offset & 7));
    object->coordinate_12 = (u16)(DAT_801d291c + offset + 0x2c);
}
