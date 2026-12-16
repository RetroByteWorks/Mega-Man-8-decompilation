
/* Assembly-guided manual reconstruction; batch 005, family F0102.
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
extern int FUN_801e0bd4();

void FUN_801e0c5c(int param_1)

{
  *(undefined1 *)(param_1 + 2) = 0;
  *(undefined1 *)(param_1 + 3) = 1;
  *(undefined1 *)(param_1 + 0x32) = 0;
  FUN_801e0bd4();
  return;
}



