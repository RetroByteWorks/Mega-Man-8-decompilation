/* Assembly-guided manual reconstruction; report a signed stage state. */
#include "mm8_simple_object_002_types.h"

u32 FUN_801e06c0(MM8StageSignedRecord *record)
{
    if (record->signed_2e >= 0)
        return 0;
    return (record->byte_31 == 0) ? 1 : 0;
}
