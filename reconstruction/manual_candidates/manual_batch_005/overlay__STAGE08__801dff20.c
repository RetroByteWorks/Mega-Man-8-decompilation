
/* Assembly-guided manual reconstruction; batch 005, family F0646.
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

undefined1 FUN_801dff20(int param_1)

{
  undefined1 uVar1;
  
  if ((*(byte *)(param_1 + 0x25) & 0x40) == 0) {
    uVar1 = *(undefined1 *)(*(int *)(param_1 + 0x4c) + 0x56);
  }
  else {
    uVar1 = *(undefined1 *)(*(int *)(param_1 + 0x4c) + 0x57);
  }
  return uVar1;
}



