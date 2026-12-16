/* Assembly-guided manual reconstruction; initialize fields only when enabled. */
typedef unsigned char u8;
volatile u8 DAT_8015d226;
void FUN_80120c28(u8 *object)
{
  if (DAT_8015d226 == 0) {
    object[1] = 1;
    object[2] = 0;
  }
}
