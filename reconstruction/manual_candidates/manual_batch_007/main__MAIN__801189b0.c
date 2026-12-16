
/* Assembly-guided manual reconstruction; batch 007, family leaf.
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
  unsigned short low;
  unsigned short high;
} GlobalHalfwords;

extern GlobalHalfwords DAT_8015e248;
extern GlobalHalfwords DAT_8015e24c;
extern void FUN_80118a6c(int object, short x, short y);

void FUN_801189b0(int object)
{
  short x = DAT_8015e248.high + 0x28;
  short y = DAT_8015e24c.high;
  FUN_80118a6c(object, x, y);
}



