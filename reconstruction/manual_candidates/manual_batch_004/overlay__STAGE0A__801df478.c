
/* Assembly-guided manual reconstruction; batch 004, family leaf. */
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
volatile unsigned short DAT_801e1e54[2];

void FUN_801df478(int param_1)

{
  unsigned int index = *(byte *)(param_1 + 0x51) * 2;
  *(undefined2 *)(param_1 + 0xe) = DAT_801e1e54[index];
  *(undefined2 *)(param_1 + 0x12) = DAT_801e1e54[index + 1];
}



