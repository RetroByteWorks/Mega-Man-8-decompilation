#ifndef MM8_FRESH_UNTOUCHED_002_TYPES_H
#define MM8_FRESH_UNTOUCHED_002_TYPES_H

/* Assembly-guided manual reconstruction; C89-compatible PSX aliases. */
typedef unsigned char u8;
typedef signed short s16;
typedef unsigned short u16;
typedef unsigned int u32;
typedef signed int s32;

extern void FUN_8010488c(int object, int mode);
extern void FUN_801049c0(int object);
extern void FUN_80104a68(int object);
extern int FUN_80104d68(void);
extern void FUN_8010544c(int object, int effect);
extern void FUN_80107bf4(int object, int table, int count);

extern s32 DAT_8015e248;
extern u8 DAT_8015e2b0;
extern u8 DAT_801b29a1;
extern u8 DAT_801cf53c;
extern u8 DAT_801c336e;
extern s16 DAT_801d2936;

#endif

