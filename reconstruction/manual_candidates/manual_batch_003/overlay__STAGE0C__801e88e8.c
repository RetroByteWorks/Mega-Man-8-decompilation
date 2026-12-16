/* Assembly-guided manual reconstruction; copy one flag bit between fields. */
typedef unsigned char u8;
void FUN_801e88e8(u8 *object) { object[0x43] = object[0x33] & 1; }
