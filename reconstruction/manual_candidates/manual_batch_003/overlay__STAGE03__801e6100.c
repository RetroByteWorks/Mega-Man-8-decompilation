/* Assembly-guided manual reconstruction; shared F0335 coordinate setup. */
typedef unsigned short u16;
volatile u16 DAT_8015e24a;
volatile u16 DAT_8015e24e;
void FUN_801e6100(const void *object)
{
  DAT_8015e24a = (u16)(*(const short *)((const char *)object + 0xe) - 8);
  DAT_8015e24e = (u16)(*(const short *)((const char *)object + 0x12) - 0x12);
}
