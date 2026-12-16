/* Assembly-guided manual reconstruction; family F0240. */
unsigned int FUN_801dd25c(int value)
{
  unsigned int remaining = 0xc0U - (unsigned int)value;
  unsigned int high = (remaining & 0xffU) >> 4;
  unsigned int carry = (remaining & 8U) != 0;
  return (high + carry) & 0xfU;
}
