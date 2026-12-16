/* Assembly-guided manual reconstruction; family F0563. */
void FUN_801f40d4(unsigned char *object)
{
  *(int *)(object + 0x18) = -0x4000;
  *(int *)(object + 0x20) = 0x4000;
  *(int *)(object + 0x14) = 0;
  object[0x58] = 0;
  object[3] = 1;
}
