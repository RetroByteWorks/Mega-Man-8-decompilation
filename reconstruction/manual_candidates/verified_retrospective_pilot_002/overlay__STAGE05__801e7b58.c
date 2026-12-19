/* Assembly-guided manual reconstruction; verified retrospective pilot 002.
 * Identity: overlay:STAGE05:0x801e7b58.
 * Mechanism: typed-object animation initializer with byte lookup and
 * resident animation helper. Original disassembly fixes the field widths,
 * helper mode, global halfword, and table base.
 */
#include "mm8_verified_retrospective_pilot_002_types.h"

extern volatile u16 DAT_801703ee;
extern volatile u8 DAT_80159f64[];
extern void FUN_8010488c(s32 object, s32 mode);

void FUN_801e7b58(s32 object)
{
    u8 *obj;
    u8 value;

    obj = (u8 *)object;
    obj[0x27] = 0x53;
    *(u16 *)(obj + 0x2c) = DAT_801703ee;
    value = DAT_80159f64[obj[0x27]];
    *(u32 *)(obj + 0x14) = 0;
    *(u32 *)(obj + 0x1c) = 0;
    *(u32 *)(obj + 0x18) = 0;
    *(u32 *)(obj + 0x20) = 0;
    obj[0x25] = 0;
    obj[0x26] = 5;
    FUN_8010488c(object, 2);
    obj[0x24] = value;
    obj[1] = 1;
}
