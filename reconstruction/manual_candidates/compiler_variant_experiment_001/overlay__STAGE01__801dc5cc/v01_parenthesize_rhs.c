
/* Assembly-guided manual reconstruction; batch 006, family F0047.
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

void FUN_801dc5cc(int param_1)

{
  byte state = (*(byte *)(param_1 + 7));
  byte flags = *(byte *)(param_1 + 0x33);
  if ((state < 3) && ((flags & 0x30) != 0)) {
    *(undefined1 *)(param_1 + 1) = 2;
    *(undefined1 *)(param_1 + 0x50) = 2;
  }
  return;
}



