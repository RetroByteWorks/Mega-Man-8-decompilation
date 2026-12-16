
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

void FUN_800fb6c4(int param_1)

{
  if (*(char *)(param_1 + 0xe) != '\0') {
    *(char *)(param_1 + 0xf) = *(char *)(param_1 + 0xf) + *(char *)(param_1 + 0xd);
  }
  return;
}



