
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
extern int FUN_80104d68();

int FUN_8012adb8(void)

{
  uint uVar1;
  
  uVar1 = FUN_80104d68();
  return (uVar1 & 0x7fff) << 3;
}



