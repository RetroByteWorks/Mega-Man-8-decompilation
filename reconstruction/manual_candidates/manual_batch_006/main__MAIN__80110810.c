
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

void FUN_80110810(int param_1)

{
  if ((*(ushort *)(param_1 + 0x58) & 0x8000) == 0) {
    if ((*(ushort *)(param_1 + 0x58) & 0x2000) != 0) {
                    /* Possible PsyQ macro: setLineF2() */
      *(undefined1 *)(param_1 + 0x25) = 0x40;
    }
  }
  else {
    *(undefined1 *)(param_1 + 0x25) = 0;
  }
  return;
}



