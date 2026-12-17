/* Assembly-guided type correction; object-animation subsystem campaign 001. */
/* Identity: overlay:STAGE03:801e079c. */
/* Previous source is preserved under subsystem_simple_object_007. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern int FUN_80108ed8();
extern int FUN_8012ae08();
extern u32 DAT_801b29a1;
extern signed char DAT_801e9c90[];

void FUN_801e079c(u32 param_1)
{
    signed char *cursor;
    signed char value;
    signed char *next;
    int count;

    cursor = DAT_801e9c90;
    count = 0;
    do {
        value = *cursor;
        next = cursor + 1;
        cursor += 2;
        FUN_80108ed8(param_1, (int)value, (int)*next);
        FUN_8012ae08(param_1, 0x16);
        count += 1;
    } while (count < 4);
    DAT_801b29a1 = 1;
    FUN_80105864(param_1);
}
