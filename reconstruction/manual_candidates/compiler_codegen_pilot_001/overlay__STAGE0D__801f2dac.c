/* Assembly-guided compiler code-generation pilot 001. */
/* Identity: overlay:STAGE0D:801f2dac. */
/* Experiment: shared F0537 scheduling form; keep the phase store before the
 * position load and retain the original nonzero branch polarity. */
typedef unsigned char u8;

void FUN_801f2dac(int param_1)
{
    u8 phase;
    u8 next_phase;
    int position;

    phase = *(u8 *)(param_1 + 0x5f);
    next_phase = phase + 1;
    *(u8 *)(param_1 + 0x5f) = next_phase;
    position = *(int *)(param_1 + 0x10);
    if ((phase & 0x20) != 0)
    {
        position += 0x2000;
    }
    else
    {
        position -= 0x2000;
    }
    *(int *)(param_1 + 0x10) = position;
}
