/* Assembly-guided manual reconstruction; switch-dispatch type correction. */
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: overlay_exports-production/STAGE0D/c/801db084.c */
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
extern code PTR_FUN_801f8254[];
void FUN_801db084(int param_1)

{
  PTR_FUN_801f8254[*(byte *)(param_1 + 2)]();
  return;
}


