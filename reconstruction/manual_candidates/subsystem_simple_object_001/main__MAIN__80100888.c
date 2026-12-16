/* Assembly-guided manual reconstruction; initialize a compact object state. */
#include "mm8_simple_object_types.h"

void FUN_80100888(MM8SimpleInitRecord *object, u8 type)
{
    object->active = 1;
    object->state = 1;
    object->type = type;
    object->word_08 = 0x100;
    object->word_06 = 0x100;
    object->word_18 = 0x100;
    object->word_14 = 0x100;
    object->word_16 = 0x100;
    object->word_12 = 0x100;
    object->word_28 = 0;
    object->word_26 = 0;
    object->word_10 = 0;
    object->word_0e = 0;
}
