
/* Assembly-guided manual reconstruction; batch 005, family F0489.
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

void FUN_801e6794(int param_1)

{
  undefined1 uVar1;
  uint uVar2;
  
  uVar2 = (int)*(short *)(param_1 + 0x56) - (int)*(short *)(param_1 + 0xe);
  if ((int)uVar2 < 0) {
    uVar2 = -uVar2;
  }
  uVar1 = (undefined1)(uVar2 >> 1);
  **(undefined1 **)(param_1 + 0x3c) = uVar1;
  *(undefined1 *)(*(int *)(param_1 + 0x3c) + 2) = uVar1;
  return;
}



