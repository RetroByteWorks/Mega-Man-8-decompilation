
/* Assembly-guided manual reconstruction; batch 006, family F0496.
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

void FUN_801def84(int param_1)

{
  byte *target = (byte *)*(int *)(param_1 + 0x4c);
  if ((target[0] == 0) || (target[0x58] != 0)) {
    *(undefined1 *)(param_1 + 2) = 3;
  }
}



