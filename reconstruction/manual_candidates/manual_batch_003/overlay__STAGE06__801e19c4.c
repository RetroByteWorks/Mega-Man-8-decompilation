/* Assembly-guided manual reconstruction; signed timer threshold test. */
typedef unsigned char u8;
volatile short DAT_801b2988;
u8 FUN_801e19c4(const void *object)
{
  return *(const short *)((const char *)object + 0x12) >= DAT_801b2988;
}
