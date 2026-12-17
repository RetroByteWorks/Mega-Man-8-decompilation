/* Diagnosis-driven pilot; original source preserved. */

/* Assembly-guided manual reconstruction; batch 004, family F0647. */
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

void FUN_801dff4c(int param_1,byte param_2)

{
  byte *target = (byte *)*(int *)(param_1 + 0x4c);
  if (((*(byte *)(param_1 + 0x25) & 0x40)) != 0) {
    target[0x57] = param_2;
  } else {
    target[0x56] = param_2;
  }
}



