/* Assembly-guided manual reconstruction; clear indexed resident state. */
typedef unsigned char u8;
volatile u8 DAT_801c3352[0x100];
void FUN_8011c4ec(u8 *object) { DAT_801c3352[object[6]] = 0; }
