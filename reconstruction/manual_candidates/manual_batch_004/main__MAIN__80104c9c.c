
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

void FUN_80104c9c(int param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x14) + *(int *)(param_1 + 0x1c);
  *(int *)(param_1 + 0x14) = iVar1;
  *(int *)(param_1 + 0x10) = *(int *)(param_1 + 0x10) - *(int *)(param_1 + 0x18);
  *(int *)(param_1 + 0xc) = *(int *)(param_1 + 0xc) + iVar1;
  return;
}



