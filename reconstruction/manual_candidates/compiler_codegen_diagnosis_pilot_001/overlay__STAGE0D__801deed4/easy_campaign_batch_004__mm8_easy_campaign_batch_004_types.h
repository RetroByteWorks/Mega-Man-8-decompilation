/* Assembly-guided manual reconstruction; repository-local C89 aliases. */
typedef unsigned char u8;
typedef signed char s8;
typedef unsigned short u16;
typedef unsigned int u32;
typedef unsigned long long u64;
typedef unsigned char byte;
typedef unsigned char u_char;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef int bool;
#define false 0
#define true 1
typedef void (*code)();

/* Target tables and data remain external read-only evidence. */
extern code PTR_LAB_801382d8[256];
extern code PTR_LAB_80138308[256];
extern u32 DAT_801378a8;
extern u32 DAT_8015ea8b;
extern u32 *DAT_8016d294;
extern u32 *DAT_801b1240;
extern u32 DAT_801b29a0;
extern u32 PTR_DAT_80137850;
extern int FUN_800fb9c0();
extern int FUN_8010724c();
extern int FUN_8012a5b4();
extern int FUN_8012ad70();
extern int FUN_801dac78();
extern int FUN_801df50c();
extern int FUN_801df90c();
extern bool FUN_801e0fd8(int, char);
extern int FUN_801e59f4();
extern int FUN_801e81c8();
extern int FUN_801f72b4();
extern int func_0x801048dc();
extern int func_0x8010544c();
