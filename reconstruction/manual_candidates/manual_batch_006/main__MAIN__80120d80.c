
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

bool FUN_80120d80(ushort *param_1)

{
  ushort uVar1;
  uint uVar2;
  ushort uVar3;
  ushort *puVar4;
  
  puVar4 = param_1 + 1;
  uVar3 = 0;
  uVar2 = 0;
  do {
    uVar1 = *puVar4;
    puVar4 = (ushort *)((int)puVar4 + 1);
    uVar2 = uVar2 + 1;
    uVar3 = uVar3 + (byte)uVar1;
  } while (uVar2 < 0x32);
  return ((*param_1 ^ uVar3) & 0x7fff) != 0;
}



