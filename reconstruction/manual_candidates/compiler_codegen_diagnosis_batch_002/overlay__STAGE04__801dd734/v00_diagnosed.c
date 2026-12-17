/* Diagnosis-driven pilot; original source preserved. */
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: overlay_exports-production/STAGE04/c/801dd734.c */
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

void FUN_801dd734(int param_1)

{
  undefined4 uVar1;
  
  if (((*(byte *)(param_1 + 7) & 0x10)) != 0) {
    uVar1 = 0x14000;
  } else {
    uVar1 = 0xfffec000;
  }
  *(undefined4 *)(param_1 + 0x14) = uVar1;
  *(undefined4 *)(param_1 + 0x1c) = 0;
  *(undefined4 *)(param_1 + 0x18) = 0;
  *(undefined4 *)(param_1 + 0x20) = 0;
  return;
}


