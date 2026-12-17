/* Assembly-guided manual reconstruction; repository-local C89 aliases. */
typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;
typedef unsigned char byte;
typedef void (*code)();

/* Target data and selector tables remain external read-only inputs. */
extern code PTR_FUN_801e2900[256];
extern code PTR_FUN_801e290c[256];
extern code PTR_FUN_801e6b78[256];
extern code PTR_FUN_801e6ba8[256];
extern code PTR_FUN_801f81d8[256];
extern code PTR_FUN_801f8208[256];
extern u8 DAT_8015b064;
extern u8 DAT_8015e23c;
