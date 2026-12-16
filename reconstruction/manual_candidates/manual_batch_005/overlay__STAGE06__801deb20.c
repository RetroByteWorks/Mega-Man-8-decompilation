
/* Assembly-guided manual reconstruction; batch 005, family F0490.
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

void FUN_801deb20(int param_1)

{
  int iVar1;
  int iVar2;
  
  iVar1 = (int)(((uint)*(ushort *)(param_1 + 0x56) - (uint)*(ushort *)(param_1 + 0x12)) * 0x10000)
          >> 0x11;
  iVar2 = iVar1;
  if (iVar1 < 0) {
    iVar2 = -iVar1;
  }
  *(char *)(*(int *)(param_1 + 0x3c) + 1) = (char)iVar2;
  *(char *)(*(int *)(param_1 + 0x3c) + 3) = (char)iVar1;
  return;
}



