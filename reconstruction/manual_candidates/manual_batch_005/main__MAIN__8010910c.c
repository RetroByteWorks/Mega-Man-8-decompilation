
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
volatile unsigned char DAT_8015e248;

void FUN_8010910c(int param_1)

{
  if (DAT_8015e248 < *(int *)(param_1 + 0xc)) {
    *(undefined1 *)(param_1 + 0x25) = 0;
  }
  else {
                    /* Possible PsyQ macro: setLineF2() */
    *(undefined1 *)(param_1 + 0x25) = 0x40;
  }
  return;
}



