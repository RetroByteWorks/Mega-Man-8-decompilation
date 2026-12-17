/* Assembly-guided manual reconstruction; switch-dispatch type correction. */
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: exports/c/8011263c.c */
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
extern code DAT_80138d38[];
void FUN_8011263c(int param_1)

{
  DAT_80138d38[(uint)*(byte *)(param_1 + 2)]();
  return;
}


