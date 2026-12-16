/* Assembly-guided manual reconstruction; family F0367. */
void FUN_801dc110(int object)
{
  int value = *(int *)(object + 0x18);
  if (value < (int)(0xfffaU << 16)) {
    *(int *)(object + 0x18) = (int)(0xfffaU << 16);
    *(int *)(object + 0x20) = 0;
  }
}
