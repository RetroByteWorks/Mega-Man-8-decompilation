/* Assembly-guided manual reconstruction; family F0002. */
typedef unsigned char bool8;

bool8 FUN_80104a40(unsigned char *object)
{
  bool8 result = 0;
  if (*(short *)(object + 0x2e) >= 0)
    goto done;
  result = object[0x31] == 1;
done:
  return result;
}
