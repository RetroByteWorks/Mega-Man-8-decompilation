/* Assembly-guided manual reconstruction; shared with the nearby timer tests. */
typedef unsigned char bool8;

bool8 FUN_801e6374(int object)
{
  return (int)(((unsigned int)*(unsigned short *)(object + 0x4a) -
                (unsigned int)*(unsigned short *)(object + 0x12)) * 0x10000) < 1;
}
