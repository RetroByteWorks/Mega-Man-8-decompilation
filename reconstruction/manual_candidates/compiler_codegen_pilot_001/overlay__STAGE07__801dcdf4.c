/* Assembly-guided compiler code-generation pilot 001. */
/* Identity: overlay:STAGE07:801dcdf4. */
/* Experiment: make the phase increment and store a complete statement before
 * introducing the position load, preserving the target's scheduling order. */
typedef unsigned char u8;

void FUN_801dcdf4(int param_1)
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
