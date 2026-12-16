/* Assembly-guided manual reconstruction; family F0484. */
typedef unsigned char u8;

void FUN_801de45c(u8 *object)
{
  u8 state = object[7] != 0 ? 2 : 1;
  object[2] = state;
}
