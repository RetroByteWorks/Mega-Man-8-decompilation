/* Assembly-guided manual reconstruction; apply the paired short delta. */
typedef unsigned short u16;
int FUN_80106a6c(void *destination, const u16 *delta)
{
  u16 *value = (u16 *)((char *)destination + 0x12);
  *value = (u16)((short)*value - (short)delta[2] + (short)delta[3]);
  return 1;
}
