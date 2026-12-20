#ifndef MM8_FRESH_UNTOUCHED_004_TYPES_H
#define MM8_FRESH_UNTOUCHED_004_TYPES_H

/* Assembly-guided manual reconstruction; C89-compatible PSX aliases. */
typedef unsigned char u8;
typedef signed char s8;
typedef unsigned short u16;
typedef signed short s16;
typedef unsigned int u32;
typedef signed int s32;

extern void FUN_80103184(int object);
extern int FUN_801047c8(int object);
extern int FUN_80104820(int object, int field, int value);
extern void FUN_8010488c(int object, int mode);
extern void FUN_801049c0(int object);
extern void FUN_80104a68(int object);
extern void FUN_80104c34(int object);
extern void FUN_80104c58(int object);
extern void FUN_80104ccc(int object);
extern void FUN_80105864(int object);
extern void FUN_801058bc(int object);
extern void FUN_80106214(int object);
extern void FUN_801072a0(int object);

extern void FUN_801e23b8(int object);
extern void FUN_801e2614(int object);
extern void FUN_801dbc0c(int object);
extern void FUN_801dbe68(int object);
extern void FUN_801de344(int x, int y, int count, int frame);
extern void FUN_801e3830(void);
extern void FUN_801e3774(int object);
extern void FUN_801dd560(int object);
extern void FUN_801dd5b4(int object);
extern void FUN_801f3518(int object);
extern void FUN_801f356c(int object);
extern void FUN_801e095c(void);
extern void FUN_801e08a0(int object);
extern void FUN_801e4200(int object);
extern void FUN_801e3e94(void);
extern void FUN_801e3c14(int object);
extern void FUN_801f42fc(int x, int y, int count, int frame);

extern u8 DAT_80159f98;
extern u8 DAT_80159f64;
extern u8 DAT_801629f1;
extern u8 DAT_801b29a2;
extern u8 DAT_801c3371;
extern u16 DAT_8017042a;
extern u16 DAT_801703b0;
extern u16 DAT_80170462;
extern u32 DAT_80170574;
extern u16 DAT_801e0bdc[];

#endif
