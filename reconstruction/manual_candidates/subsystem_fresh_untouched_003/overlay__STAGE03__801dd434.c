/* Assembly-guided manual reconstruction.
 * Identity: overlay:STAGE03:0x801dd434.
 * Evidence: signed fixed-point bounds, related-record access, and
 * resolved movement helper contract. */
#include "mm8_fresh_untouched_003_types.h"

extern void FUN_801dd4d4(void);
extern int FUN_801ddbd0(int object, int related);

void FUN_801dd434(int object)
{
    int y_delta;
    int x_delta;
    u32 related;

    FUN_801dd4d4();
    y_delta = *(s16 *)(object + 0x12) - DAT_801d291c + 0x138;
    if ((u32)y_delta < 0x361) {
        x_delta = *(s16 *)(object + 0x0e) - DAT_801d291a;
        if (x_delta >= -0x164) {
            return;
        }
    }
    related = *(u32 *)(object + 0x4c);
    if (*(u8 *)(object + 0x56) == 0) {
        if (FUN_801ddbd0(object, (int)related) != 0) {
            *(u8 *)(related + 0x57) = 3;
        }
    }
    FUN_801058bc(object);
}

