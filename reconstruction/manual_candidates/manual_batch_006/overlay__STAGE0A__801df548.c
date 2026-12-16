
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

void FUN_801df548(int param_1)

{
  char *pcVar1;
  
  pcVar1 = *(char **)(param_1 + 0x4c);
  if (*pcVar1 != '\0') {
    pcVar1[0x52] = pcVar1[0x52] & ~(byte)(1 << (*(byte *)(param_1 + 0x51) & 0x1f));
  }
  return;
}



