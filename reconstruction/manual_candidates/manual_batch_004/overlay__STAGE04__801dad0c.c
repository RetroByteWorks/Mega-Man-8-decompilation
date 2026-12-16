
/* Assembly-guided manual reconstruction; batch 004, family F0365. */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);

bool FUN_801dad0c(int param_1)

{
  byte flag = *(byte *)(param_1 + 0x33) & 0x80;
  if (flag == 0) {
    *(undefined1 *)(param_1 + 1) = 4;
    *(undefined1 *)(param_1 + 2) = 0;
    return 1;
  }
  return 0;
}



