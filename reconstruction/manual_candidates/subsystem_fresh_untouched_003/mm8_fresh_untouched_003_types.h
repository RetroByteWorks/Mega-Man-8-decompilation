#ifndef MM8_FRESH_UNTOUCHED_003_TYPES_H
#define MM8_FRESH_UNTOUCHED_003_TYPES_H

/* Assembly-guided manual reconstruction; C89-compatible PSX aliases. */
typedef unsigned char u8;
typedef unsigned short u16;
typedef signed short s16;
typedef unsigned int u32;
typedef signed int s32;

extern void FUN_8010488c(int object, int mode);
extern void FUN_801049c0(int object);
extern void FUN_80104a68(int object);
extern void FUN_8010544c(int object, int effect);
extern void FUN_80105864(int object);
extern void FUN_801058bc(int object);
extern void FUN_80111ef8(int type, int value);

extern s16 DAT_801d291a;
extern s16 DAT_801d291c;

#endif

