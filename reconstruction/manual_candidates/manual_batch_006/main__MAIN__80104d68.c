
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
volatile unsigned char DAT_8015d220;

int FUN_80104d68(void)

{
  uint uVar1;
  uint uVar2;
  
  uVar1 = DAT_8015d220 * 3 >> 0x10;
  uVar2 = DAT_8015d220 + uVar1;
  DAT_8015d220 = uVar2 & 0xffff | uVar1 << 0x10;
  return (int)(short)uVar2;
}



