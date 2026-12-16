#ifndef MM8_SIMPLE_OBJECT_TYPES_H
#define MM8_SIMPLE_OBJECT_TYPES_H

#include "../subsystem_object_movement_001/mm8_object_types.h"

typedef struct MM8SimpleInitRecord {
    u8 active;
    u8 state;
    u8 reserved_02[3];
    u8 type;
    u16 word_06;
    u16 word_08;
    u8 reserved_0a[4];
    u16 word_0e;
    u16 word_10;
    u16 word_12;
    u16 word_14;
    u16 word_16;
    u16 word_18;
    u8 reserved_1a[0x0c];
    u16 word_26;
    u16 word_28;
} MM8SimpleInitRecord;

typedef struct MM8EffectRecord {
    u8 reserved_00[2];
    u8 state_02;
    u8 state_03;
    u8 reserved_04[0x58];
    u16 flags_5c;
    u8 reserved_5e[8];
    u8 flags_66;
    u8 reserved_67[6];
    u8 state_6d;
    u8 reserved_6e[0x1c];
    u8 state_8a;
} MM8EffectRecord;

typedef struct MM8ModeRecord {
    u8 reserved_00;
    u8 state_01;
    u8 state_02;
    u8 reserved_03[0x12];
    u8 mode_15;
} MM8ModeRecord;

typedef struct MM8BatchNode {
    u8 reserved_00[0x52];
    u8 byte_52;
    u8 reserved_53;
    struct MM8BatchNode *next_54;
} MM8BatchNode;

typedef struct MM8BatchRoot {
    u8 reserved_00[0x0c];
    MM8BatchNode *first_0c;
} MM8BatchRoot;

typedef struct MM8PhaseRecord {
    u8 reserved_00[0x12];
    u16 coordinate_12;
    u8 reserved_14[0x40];
    u8 phase_54;
} MM8PhaseRecord;

typedef struct MM8IndexRecord {
    u8 reserved_00[0x10];
    u8 row_10;
    u8 column_11;
} MM8IndexRecord;

extern u8 DAT_801c29ac[];
extern u8 DAT_801d2915;
extern u16 DAT_801d293a;
extern u16 DAT_801d293c;

typedef char MM8SimpleObject_pointer_must_be_32_bit[(sizeof(void *) == 4) ? 1 : -1];
typedef char MM8SimpleInitRecord_size_must_be_0x2a[(sizeof(MM8SimpleInitRecord) == 0x2a) ? 1 : -1];
/* The byte extent is 0x8b; the C object rounds to its 2-byte field alignment. */
typedef char MM8EffectRecord_size_must_be_0x8c[(sizeof(MM8EffectRecord) == 0x8c) ? 1 : -1];
typedef char MM8ModeRecord_size_must_be_0x16[(sizeof(MM8ModeRecord) == 0x16) ? 1 : -1];
typedef char MM8BatchNode_size_must_be_0x58[(sizeof(MM8BatchNode) == 0x58) ? 1 : -1];
/* The byte extent is 0x55; the C object rounds to its 2-byte field alignment. */
typedef char MM8PhaseRecord_size_must_be_0x56[(sizeof(MM8PhaseRecord) == 0x56) ? 1 : -1];
typedef char MM8IndexRecord_size_must_be_0x12[(sizeof(MM8IndexRecord) == 0x12) ? 1 : -1];

#endif
