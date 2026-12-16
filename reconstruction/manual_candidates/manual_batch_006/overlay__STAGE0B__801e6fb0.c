
/* Assembly-guided manual reconstruction; batch 006, family F0347.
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

bool FUN_801e6fb0(int param_1)

{
  char cVar1;
  char *pcVar2;
  
  pcVar2 = *(char **)(param_1 + 0x44);
  cVar1 = *pcVar2;
  if (cVar1 != '\0') {
    *(undefined2 *)(param_1 + 0xe) = *(undefined2 *)(pcVar2 + 0xe);
    *(undefined2 *)(param_1 + 0x12) = *(undefined2 *)(pcVar2 + 0x12);
  }
  return cVar1 != '\0';
}



