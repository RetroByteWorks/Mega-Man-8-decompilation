
/* Assembly-guided manual reconstruction; batch 005, family leaf.
 */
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

void FUN_80104ccc(int object)
{
  *(int *)(object + 0x18) = *(int *)(object + 0x18) - *(int *)(object + 0x20);
  *(int *)(object + 0xc) = *(int *)(object + 0xc) + *(int *)(object + 0x14);
  *(int *)(object + 0x10) = *(int *)(object + 0x10) - *(int *)(object + 0x18);
}



