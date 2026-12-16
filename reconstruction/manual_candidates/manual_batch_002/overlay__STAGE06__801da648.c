/* Assembly-guided manual reconstruction; family F0380. */
void FUN_801da648(int object)
{
  int value = *(int *)(object + 0x18);
  if ((int)(0xfffaU << 16) < value)
    return;
  *(int *)(object + 0x20) = 0;
}
