/* Diagnosis-driven pilot; original source preserved. */

/* Assembly-guided manual reconstruction; batch 007, family leaf.
 */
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

void FUN_80127f18(int param_1)

{
  byte bVar1;
  short sVar2;
  
  bVar1 = *(char *)(param_1 + 0x59) + 1;
  *(byte *)(param_1 + 0x59) = bVar1;
  if (((bVar1 & 8)) != 0) {
    sVar2 = *(short *)(param_1 + 0x12) + 1;
  } else {
    sVar2 = *(short *)(param_1 + 0x12) + -1;
  }
  *(short *)(param_1 + 0x12) = sVar2;
  return;
}



