
/* Assembly-guided manual reconstruction; batch 006, family leaf.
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

void FUN_80110920(int param_1)

{
  ushort flags = (*(ushort *)(param_1 + 0x58));
  if ((flags & 0x4000) != 0 && ((*(ushort *)(param_1 + 0x5c) & 0x60) != 0)) {
    *(undefined1 *)(param_1 + 2) = 7;
    *(undefined1 *)(param_1 + 3) = 0;
  }
}



