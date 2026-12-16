/* Assembly-guided manual reconstruction; combine threshold and flag bits. */
typedef unsigned char u8;
volatile int DAT_8015e248;
u8 FUN_801dc310(const void *object)
{
  const u8 *bytes = (const u8 *)object;
  return (u8)(((*(const int *)((const char *)object + 0xc) <= DAT_8015e248) << 6) ^ (bytes[0x25] & 0x40));
}
