/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE0A:801dd694.
 * Evidence: 25-instruction initializer with one shared pointer constant,
 * fixed byte fields, and two resolved helper calls. */
#include "easy_campaign_single_801dd694_001__mm8_easy_campaign_single_801dd694_001_types.h"

void FUN_801dd694(int *object)
{
    int mm8_codegen_temp;
    u32 pointer;

    pointer = (u32)&DAT_801e1e20;
    *(u32 *)((char *)object + 0x3c) = pointer;
    *(u32 *)((char *)object + 0x38) = pointer;
    *(u8 *)((char *)object + 0x50) = 0;
    *(u8 *)((char *)object + 0x53) = 0;
    *(u8 *)((char *)object + 0x54) = 0;
    *(u8 *)((char *)object + 0x5e) = 0;
    *(u8 *)((char *)object + 2) = 1;
    *(u8 *)((char *)object + 3) = 0;
    *(u8 *)((char *)object + 4) = 0;
    mm8_codegen_temp = object;
    FUN_801df50c(mm8_codegen_temp);
    FUN_801e14e0(object, 0);
}
