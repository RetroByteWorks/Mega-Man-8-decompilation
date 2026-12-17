/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern u32 DAT_80158f5c;
extern int FUN_8010757c();
bool FUN_801e18e0(void)

{
  char cVar1;
  
  cVar1 = FUN_8010757c();
  return cVar1 == '\x01' && DAT_80158f5c == '\x05';
}
