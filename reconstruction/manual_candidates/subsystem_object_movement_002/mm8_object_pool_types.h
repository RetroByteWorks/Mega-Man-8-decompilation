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

/* The compact layouts are distinct pools even though their record sizes
 * agree.  Keeping named aliases prevents a C source from silently treating
 * pool C and pool E as one address/ownership contract. */
typedef MM8CompactRecord MM8PoolCRecord;
typedef MM8CompactRecord MM8PoolERecord;

/* Five independently established pool contracts. */
#define MM8_POOL_A_STRIDE 0x60
#define MM8_POOL_B_STRIDE 0x60
#define MM8_POOL_C_STRIDE 0x40
#define MM8_POOL_D_STRIDE 0x50
#define MM8_POOL_E_STRIDE 0x40
#define MM8_POOL_A_CAPACITY 0x40
#define MM8_POOL_B_CAPACITY 0x20
#define MM8_POOL_C_CAPACITY 0x40
#define MM8_POOL_D_CAPACITY 0x20
#define MM8_POOL_E_CAPACITY 0x80

/* Animation records are four bytes: signed frame/command, duration, and a
 * second byte whose exact command semantics remain unresolved. */
typedef struct MM8AnimationRecord {
    s16 frame;
    u8 duration;
    u8 phase;
} MM8AnimationRecord;

typedef const MM8AnimationRecord *MM8AnimationSequence;
typedef MM8AnimationSequence const *MM8AnimationGroup;
typedef MM8AnimationGroup const *MM8AnimationTable;

typedef char MM8PoolBRecord_size_must_be_0x60[(sizeof(MM8PoolBRecord) == 0x60) ? 1 : -1];
typedef char MM8CompactRecord_size_must_be_0x40[(sizeof(MM8CompactRecord) == 0x40) ? 1 : -1];
typedef char MM8PoolARecord_size_must_be_0x60[(sizeof(MM8PoolARecord) == 0x60) ? 1 : -1];
typedef char MM8PoolDRecord_size_must_be_0x50[(sizeof(MM8PoolDRecord) == 0x50) ? 1 : -1];
typedef char MM8AnimationRecord_size_must_be_4[(sizeof(MM8AnimationRecord) == 4) ? 1 : -1];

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
