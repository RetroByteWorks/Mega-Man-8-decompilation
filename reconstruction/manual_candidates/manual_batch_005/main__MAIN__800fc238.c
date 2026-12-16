
/* Assembly-guided manual reconstruction; batch 005, family leaf.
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
volatile unsigned char DAT_80136f7c;
volatile unsigned char DAT_80136f80;
volatile unsigned char DAT_80136f84;

void FUN_800fc238(int param_1,int param_2)

{
  param_1 = param_1 * 0xc;
  *(undefined4 *)(param_2 + 0x10) = *(undefined4 *)(&DAT_80136f80 + param_1);
  *(undefined4 *)(param_2 + 0x1c) = *(undefined4 *)(&DAT_80136f84 + param_1);
  *(undefined4 *)(param_2 + 0x20) = *(undefined4 *)(&DAT_80136f7c + param_1);
  return;
}



