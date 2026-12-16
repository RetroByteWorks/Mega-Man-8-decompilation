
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
volatile unsigned char DAT_801e6cf0;

bool FUN_801d99bc(int param_1)

{
  return (*(byte *)(((byte)(&DAT_801e6cf0)[*(byte *)(param_1 + 0x5c)] & 7) + 0x80139548) &
         *(byte *)(((byte)(&DAT_801e6cf0)[*(byte *)(param_1 + 0x5c)] >> 3) + 0x8016d2fb)) != 0;
}



