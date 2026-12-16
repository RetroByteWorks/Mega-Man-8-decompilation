/* Assembly-guided manual reconstruction; clear two words in an indexed slot. */
typedef unsigned char u8;
typedef unsigned int u32;
volatile u8 DAT_801b28fc[0x200];
void FUN_8010373c(int index)
{
  u8 *slot = (u8 *)DAT_801b28fc + index * 8;
  *(u32 *)(slot + 0) = 0;
  *(u32 *)(slot + 4) = 0;
}
