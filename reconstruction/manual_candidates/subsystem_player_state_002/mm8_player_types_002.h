#ifndef MM8_PLAYER_TYPES_002_H
#define MM8_PLAYER_TYPES_002_H

/*
 * Keep pilot 001's header and fingerprints intact while replacing only the
 * independently established 80107204 return contract for this correction.
 */
#define FUN_80107204 FUN_80107204_legacy_decl
#include "../subsystem_player_state_001/mm8_player_types.h"
#undef FUN_80107204

u8 FUN_80107204(int x, int y);

#endif
