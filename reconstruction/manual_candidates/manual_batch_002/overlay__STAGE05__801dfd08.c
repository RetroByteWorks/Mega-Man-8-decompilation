/* Assembly-guided manual reconstruction of an unsigned byte bound check. */
typedef unsigned char u8;
typedef unsigned char bool8;

bool8 FUN_801dfd08(u8 *object)
{
  return object[0x47] < 0x15;
}
