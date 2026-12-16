
/* Assembly-guided manual reconstruction; batch 004, family leaf. */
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
volatile signed char DAT_801b29a1;

void FUN_801f4dd4(int param_1)

{
  int delta = *(short *)(param_1 + 0xe) - 0x860;
  if (delta < 0) {
    delta = *(short *)(param_1 + 0xe) - 0x851;
  }
  DAT_801b29a1 = (signed char)(delta >> 4);
}



