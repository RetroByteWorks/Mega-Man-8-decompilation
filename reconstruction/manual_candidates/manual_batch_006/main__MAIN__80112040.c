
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
volatile unsigned char DAT_80159064;
volatile unsigned char DAT_8016ca90;

void FUN_80112040(undefined2 *param_1)

{
  undefined2 uVar1;
  uint uVar2;
  undefined2 *puVar3;
  
  puVar3 = &DAT_80159064;
  uVar2 = 0;
  do {
    uVar1 = *param_1;
    param_1 = param_1 + 1;
    uVar2 = uVar2 + 1;
    *puVar3 = uVar1;
    puVar3 = puVar3 + 1;
  } while (uVar2 < 0x10);
  DAT_8016ca90 = 1;
  return;
}



