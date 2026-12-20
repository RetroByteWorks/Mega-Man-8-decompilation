/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE07:0x801dd89c.
 * Evidence: lifecycle branch on +0x03 followed by verified
 * animation advance. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801dd8f0(void);
extern void FUN_801dd9b0(int object);

void FUN_801dd89c(int object)
{
    if (*(u8 *)(object + 0x03) == 0) {
        FUN_801dd8f0();
    } else {
        FUN_801dd9b0(object);
    }
    FUN_801049c0(object);
}

