/* Assembly-guided manual reconstruction; initialize a compact record. */
typedef unsigned char u8;
int FUN_8011ee14(u8 *object, u8 value)
{
  object[0] = 2;
  object[0xc] = value;
  return 2;
}
