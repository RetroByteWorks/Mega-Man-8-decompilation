/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE09:801db18c.
 * Evidence: compact object-wrapper flow with reviewed pointer, halfword,
 * byte offsets, and a conditional helper call. */
#include "mm8_easy_campaign_single_801db18c_001_types.h"

void FUN_801db18c(int *object)
{
    int source;

    FUN_801049c0(object);
    source = *(int *)((char *)object + 0x50);
    *(u16 *)((char *)object + 0xe) = *(u16 *)((char *)source + 0xe);
    *(u16 *)((char *)object + 0x12) =
        *(u16 *)((char *)source + 0x12) + 0x28;
    if (*(u8 *)((char *)source + 0x54) != 0)
        FUN_80104a68(object);
}
