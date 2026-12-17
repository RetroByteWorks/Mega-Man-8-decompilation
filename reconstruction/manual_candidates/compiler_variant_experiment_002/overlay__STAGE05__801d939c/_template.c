/* Assembly-guided compiler code-generation pilot 001. */
/* Identity: overlay:STAGE05:801d939c. */
/* Experiment: preserve the store across the call so GCC can place it in the
 * jal delay slot, as shown by the target and the verified call-frame anchors. */
typedef unsigned char u8;

extern void FUN_801d9290(void);

void FUN_801d939c(int param_1)
{
    *(u8 *)(param_1 + 2) = 1;
    FUN_801d9290();
}
