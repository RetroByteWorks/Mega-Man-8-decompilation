
/* Assembly-guided manual reconstruction; batch 004, family F0537. */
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

void FUN_801f2dac(int param_1)

{
  int position;
  byte phase = *(byte *)(param_1 + 0x5f);
  *(byte *)(param_1 + 0x5f) = phase + 1;
  position = *(int *)(param_1 + 0x10);
  if ((phase & 0x20) != 0) {
    position += 0x2000;
  } else {
    position -= 0x2000;
  }
  *(int *)(param_1 + 0x10) = position;
}



