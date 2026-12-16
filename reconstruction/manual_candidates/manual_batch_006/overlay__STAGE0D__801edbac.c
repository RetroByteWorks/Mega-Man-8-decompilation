
/* Assembly-guided manual reconstruction; batch 006, family F0625.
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

void FUN_801edbac(int param_1)

{
  char cVar1;
  
  cVar1 = -0x70;
  if (*(char *)(param_1 + 0x52) != -0x80) {
    cVar1 = *(char *)(param_1 + 0x52) + -0x10;
  }
  *(char *)(param_1 + 0x52) = cVar1;
  if (*(char *)(param_1 + 0x52) == -0x80) {
    *(undefined1 *)(param_1 + 2) = 2;
  }
  return;
}



