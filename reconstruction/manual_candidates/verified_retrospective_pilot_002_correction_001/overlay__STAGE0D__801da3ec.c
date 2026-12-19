/* Assembly-guided diagnosis-driven correction 001 for verified retrospective
 * pilot 002. Identity: overlay:STAGE0D:0x801da3ec.
 * Evidence: the target keeps constants 1 and 6 live in s1/s2 around
 * FUN_8010488c; use semantically justified u32 locals so their lifetime is
 * visible to the compiler. The byte store is semantically before the
 * helper and is written immediately before the call so the backend may place
 * it in the target jal delay slot. No register binding or padding is used.
 */
#include "../verified_retrospective_pilot_002/mm8_verified_retrospective_pilot_002_types.h"

extern void FUN_8010488c(s32 object, s32 mode);

void FUN_801da3ec(s32 object)
{
    u8 *obj;
    u8 *parent;
    u32 one;
    u32 six;

    obj = (u8 *)object;
    parent = *(u8 **)(obj + 0x58);
    one = 1U;
    six = 6U;
    parent[0x15] = (u8)one;
    obj[0x51] = (u8)one;
    obj[0x52] = (u8)six;
    FUN_8010488c(object, 3);
    *(u32 *)(obj + 0x18) = 0x20710;
    *(u32 *)(obj + 0x14) = 0;
    *(u32 *)(obj + 0x20) = 0x3000;
    obj[0x50] = (u8)six;
    obj[3] = (u8)one;
}
