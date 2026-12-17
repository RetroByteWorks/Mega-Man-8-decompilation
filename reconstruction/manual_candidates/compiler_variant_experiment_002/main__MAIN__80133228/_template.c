/* Assembly-guided manual reconstruction; write a byte through five linked nodes. */
#include "subsystem_simple_object_001__mm8_simple_object_types.h"

void FUN_80133228(MM8BatchRoot *root, u8 value)
{
    MM8BatchNode *node;
    u32 index;

    node = root->first_0c;
    for (index = 0; index < 5; index += 1)
    {
        node->byte_52 = value;
        node = node->next_54;
    }
}
