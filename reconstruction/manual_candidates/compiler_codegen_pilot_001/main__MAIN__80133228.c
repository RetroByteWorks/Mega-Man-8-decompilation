/* Assembly-guided compiler code-generation pilot 001. */
/* Identity: main:MAIN:80133228. */
/* Experiment: increment before the linked-node body and test against six;
 * this expresses the observed sltiu/branch-delay counter lifetime. */
#include "../subsystem_simple_object_001/mm8_simple_object_types.h"

void FUN_80133228(MM8BatchRoot *root, u8 value)
{
    MM8BatchNode *node;
    u32 index;

    node = root->first_0c;
    index = 0;
    do
    {
        index += 1;
        node->byte_52 = value;
        node = node->next_54;
    } while (index < 5);
}
