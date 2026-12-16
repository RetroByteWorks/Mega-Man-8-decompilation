
/* Assembly-guided manual reconstruction; batch 007, family leaf.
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

void FUN_801e05e8(int param_1,undefined1 param_2,undefined1 param_3,undefined1 param_4)

{
  *(undefined1 *)(param_1 + 0x39) = param_2;
  *(undefined1 *)(param_1 + 1) = 4;
  *(undefined1 *)(param_1 + 0x3a) = param_3;
  *(undefined1 *)(param_1 + 0x38) = param_4;
  func_0x8010488c(param_1,2);
  return;
}



