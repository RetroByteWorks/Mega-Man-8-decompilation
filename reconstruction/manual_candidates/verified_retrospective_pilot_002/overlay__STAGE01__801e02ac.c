/* Assembly-guided manual reconstruction; verified retrospective pilot 002.
 * Identity: overlay:STAGE01:0x801e02ac.
 * Mechanism: F0089 typed-object animation initializer; exact sibling
 * disassembly at STAGE0D:0x801da3ec supplies independent family evidence.
 * The helper prototype, byte/word field widths, and evaluation order follow
 * the original disassembly. No speculative variant is included.
 */
#include "mm8_verified_retrospective_pilot_002_types.h"

extern void FUN_8010488c(s32 object, s32 mode);

void FUN_801e02ac(s32 object)
{
    u8 *obj;
    u8 *parent;
    u8 one;
    u8 six;

    obj = (u8 *)object;
    parent = *(u8 **)(obj + 0x58);
    one = 1;
    six = 6;
    parent[0x15] = one;
    obj[0x51] = one;
    FUN_8010488c(object, 3);
    *(u16 *)(obj + 0x52) = (u16)six;
    *(u32 *)(obj + 0x18) = 0x20710;
    *(u32 *)(obj + 0x14) = 0;
    *(u32 *)(obj + 0x20) = 0x3000;
    obj[0x50] = six;
    obj[3] = one;
}
