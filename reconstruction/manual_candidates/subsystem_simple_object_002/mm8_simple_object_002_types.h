#ifndef MM8_SIMPLE_OBJECT_002_TYPES_H
#define MM8_SIMPLE_OBJECT_002_TYPES_H

#include "../subsystem_object_movement_001/mm8_object_types.h"

typedef struct MM8StageSignedRecord {
    u8 reserved_00[0x2e];
    s16 signed_2e;
    u8 byte_30;
    u8 byte_31;
} MM8StageSignedRecord;

typedef struct MM8StageObject {
    u8 reserved_00[2];
    u8 state_02;
    u8 state_03;
    u8 state_04;
    u8 reserved_05[2];
    u8 selector_07;
    u8 reserved_08[6];
    u16 word_0e;
    u8 reserved_10[8];
    s32 value_18;
    u8 reserved_1c[0x20];
    void *callback_3c;
    u8 reserved_40[3];
    u8 state_43;
    u8 state_44;
    u8 reserved_45[7];
    void *owner_4c;
    u8 state_50;
    u8 state_51;
    u8 state_52;
    u8 state_53;
    u8 state_54;
    u8 state_55;
    u8 reserved_56[6];
    u8 counter_5c;
} MM8StageObject;

typedef struct MM8PackedOrientationRecord {
    u8 reserved_00[0x0c];
    u8 orientation_0c;
    u8 orientation_0d;
} MM8PackedOrientationRecord;

extern u8 DAT_8013e020[];
extern u8 DAT_801507e5;
extern u8 DAT_801507e0[];
extern u8 DAT_8015b064;
extern u16 DAT_8015e24a;
extern u8 DAT_8015e23e;
extern u8 DAT_8015e23f;
extern u8 DAT_8015e240;
extern u8 DAT_8015e248[];
extern u8 DAT_8015e250[];
extern u8 DAT_8015e254[];
extern u8 DAT_8015e27f;
extern u8 DAT_8015e283;
extern u8 DAT_8015e2a3;
extern u8 DAT_8015e2b9;
extern u8 DAT_8015e2bb;
extern u8 DAT_8015e2be;
extern u8 DAT_8015e2c5;
extern u8 DAT_8016dc08;
extern u8 DAT_8016ef34[];
extern u8 DAT_80171c3c[];
extern u8 DAT_801b299a;
extern u8 DAT_801b299b;
extern u8 DAT_801b299c;
extern u8 DAT_801b299d;
extern u8 DAT_801b298b;
extern u8 DAT_801b2992;
extern u8 DAT_801b2993;
extern u8 DAT_801b2994;
extern u8 DAT_801c54e8[];
extern u8 DAT_801b28ec[];
extern u8 DAT_801d2917;
extern u16 DAT_801d2926;
extern u16 DAT_801d2928;
extern u16 DAT_801d292a;
extern u16 DAT_801d292c;
extern u8 DAT_801e69e8[];
extern u8 DAT_801e82dc[];
extern u8 DAT_801e9a54[];
extern u8 DAT_801e9fe8[];
extern u8 DAT_801ea304[];
extern u8 DAT_801e9d20[];
extern u8 DAT_801f82e4[];

typedef char MM8SimpleObject002_pointer_must_be_32_bit[(sizeof(void *) == 4) ? 1 : -1];
typedef char MM8StageSignedRecord_size_must_be_0x32[(sizeof(MM8StageSignedRecord) == 0x32) ? 1 : -1];
typedef char MM8StageObject_offset_4c_must_be_0x4c[(sizeof(((MM8StageObject *)0)->owner_4c) == 4) ? 1 : -1];

#endif
