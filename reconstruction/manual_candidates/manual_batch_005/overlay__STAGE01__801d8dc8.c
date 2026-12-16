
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
volatile unsigned char _DAT_8015e248;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801d8dc8(int param_1)

{
  if (_DAT_8015e248 < *(int *)(param_1 + 0xc)) {
    *(undefined1 *)(param_1 + 0x56) = 0;
  }
  else {
    *(undefined1 *)(param_1 + 0x56) = 0x40;
  }
  return;
}



