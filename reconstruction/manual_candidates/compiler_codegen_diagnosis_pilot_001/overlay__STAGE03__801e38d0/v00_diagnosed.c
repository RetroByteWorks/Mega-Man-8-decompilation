/* Diagnosis-driven pilot; original source preserved. */

/* Assembly-guided manual reconstruction; batch 007, family F0308.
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
volatile unsigned int _DAT_80170574;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e38d0(void)

{
  if ((_DAT_80170574 & 0xf) == 0) {
    func_0x8010910c();
  }
  return;
}



