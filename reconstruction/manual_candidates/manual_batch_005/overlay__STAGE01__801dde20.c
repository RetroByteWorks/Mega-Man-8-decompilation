
/* Assembly-guided manual reconstruction; batch 005, family F0061.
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

bool FUN_801dde20(int param_1)

{
  byte remaining = *(byte *)(param_1 + 0x50);
  if (remaining != 0) {
    *(byte *)(param_1 + 0x50) = remaining - 1;
    return 0;
  }
  return 1;
}



