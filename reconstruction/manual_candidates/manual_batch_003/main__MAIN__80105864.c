/* Assembly-guided manual reconstruction; clear the compact buffer layout. */
typedef unsigned char u8;
typedef unsigned int u32;
void FUN_80105864(u8 *buffer)
{
  buffer[0] = 0;
  buffer[1] = 0;
  buffer[2] = 0;
  buffer[3] = 0;
  buffer[4] = 0;
  buffer[5] = 0;
  *(u32 *)(buffer + 8) = 0;
  buffer[7] = 0;
}
