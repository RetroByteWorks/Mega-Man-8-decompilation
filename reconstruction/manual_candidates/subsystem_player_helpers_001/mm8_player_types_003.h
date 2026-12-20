#ifndef MM8_PLAYER_TYPES_003_H
#define MM8_PLAYER_TYPES_003_H

#include "../subsystem_player_state_001/mm8_player_types.h"

/*
 * Offset-backed fields recovered from the player helper family.  The names
 * remain deliberately structural until runtime semantics are confirmed.
 */
#define MM8_PLAYER_U8_AT(record, offset) (*((u8 *) (record) + (offset)))
#define MM8_PLAYER_U16_AT(record, offset) (*((u16 *) (record) + ((offset) / 2)))
#define MM8_PLAYER_BYTE_68(record) MM8_PLAYER_U8_AT((record), 0x68)
#define MM8_PLAYER_BYTE_69(record) MM8_PLAYER_U8_AT((record), 0x69)
#define MM8_PLAYER_BYTE_6C(record) MM8_PLAYER_U8_AT((record), 0x6c)
#define MM8_PLAYER_BYTE_72(record) MM8_PLAYER_U8_AT((record), 0x72)
#define MM8_PLAYER_BYTE_77(record) MM8_PLAYER_U8_AT((record), 0x77)

extern s16 DAT_801b2988;

MM8PlayerRecord *FUN_801056f4(void);

#endif
