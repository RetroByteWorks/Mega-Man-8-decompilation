/* Assembly-guided manual reconstruction; reset the resident mode bytes. */
#include "mm8_simple_object_002_types.h"

void FUN_8010bbb8(void)
{
    DAT_801b299a = 0;
    DAT_801b299b = 0x80;
    DAT_801b299c = 0x80;
    DAT_801b299d = 0x80;
}
