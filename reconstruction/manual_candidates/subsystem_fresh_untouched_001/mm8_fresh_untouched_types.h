#ifndef MM8_FRESH_UNTOUCHED_TYPES_H
#define MM8_FRESH_UNTOUCHED_TYPES_H

/* Assembly-guided manual reconstruction; C89-compatible PSX aliases. */
typedef unsigned char u8;
typedef signed char s8;
typedef unsigned short u16;
typedef signed short s16;
typedef unsigned int u32;
typedef signed int s32;

extern void FUN_8010488c(int object, int mode);
extern void FUN_801049c0(int object);
extern void FUN_80104a68(int object);
extern int FUN_80104db0(int x, int y, int width, int height);
extern int FUN_80105120(int object, int flags, int value);
extern void FUN_8010544c(int object, int effect);
extern void FUN_80105864(int object);
extern void FUN_80109080(int object);
extern void FUN_80111ef8(int type, int value);

extern s32 DAT_8015e248;
extern u8 DAT_801b29a5;
extern s16 DAT_801d2928;
extern s16 DAT_801d292a;

#endif

