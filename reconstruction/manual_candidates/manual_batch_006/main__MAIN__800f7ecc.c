
/* Assembly-guided manual reconstruction; batch 006, family leaf.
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
typedef struct {
  unsigned short state;
  unsigned short parameter;
} ThreadControl;

extern ThreadControl *DAT_801fc100;
extern void ChangeTh(int mode);

void FUN_800f7ecc(unsigned short parameter)
{
  ThreadControl *control = DAT_801fc100;
  control->parameter = parameter;
  control->state = 1;
  ChangeTh(0xff000000);
}



