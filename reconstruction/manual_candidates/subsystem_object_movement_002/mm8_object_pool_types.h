#ifndef MM8_OBJECT_POOL_TYPES_H
#define MM8_OBJECT_POOL_TYPES_H

#include "../subsystem_object_movement_001/mm8_object_types.h"

typedef struct MM8PoolBRecord {
    MM8Object object;
    u8 reserved_34[4];
    u32 allocator_word_38;
    u8 reserved_3c[0x24];
} MM8PoolBRecord;

typedef struct MM8CompactRecord {
    u8 active;
    u8 data[0x3f];
} MM8CompactRecord;

typedef struct MM8PoolARecord {
    u8 active;
    u8 data[0x5f];
} MM8PoolARecord;

typedef struct MM8PoolDRecord {
    u8 active;
    u8 data[0x4f];
} MM8PoolDRecord;

typedef char MM8PoolBRecord_size_must_be_0x60[(sizeof(MM8PoolBRecord) == 0x60) ? 1 : -1];
typedef char MM8CompactRecord_size_must_be_0x40[(sizeof(MM8CompactRecord) == 0x40) ? 1 : -1];
typedef char MM8PoolARecord_size_must_be_0x60[(sizeof(MM8PoolARecord) == 0x60) ? 1 : -1];
typedef char MM8PoolDRecord_size_must_be_0x50[(sizeof(MM8PoolDRecord) == 0x50) ? 1 : -1];

extern u8 DAT_8015b174[];
extern u8 DAT_801b12ac[];
extern u8 DAT_801d184c[];
extern u8 DAT_801d1848[];
extern u8 DAT_801b1eec[];
extern u8 DAT_801cf848[];
extern u8 DAT_801b1040[];
extern u8 DAT_801c29ac[];

void FUN_80105864(MM8Object *object);

#endif
