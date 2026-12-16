/* Assembly-guided manual reconstruction; shared with the nearby timer tests. */
typedef unsigned char bool8;

bool8 FUN_801e6358(int object)
{
  return 0x3d < (unsigned int)*(unsigned short *)(object + 0x4a) -
                (int)*(short *)(object + 0x12);
}
