#ifndef MM8_PLAYER_TYPES_H
#define MM8_PLAYER_TYPES_H

typedef unsigned char u8;
typedef signed char s8;
typedef unsigned short u16;
typedef signed short s16;
typedef unsigned int u32;
typedef signed int s32;

typedef union MM8FixedPoint {
    s32 raw;
    struct {
        s16 fraction;
        s16 integer;
    } halves;
} MM8FixedPoint;

typedef union MM8State54 {
    s32 word;
    u8 byte;
} MM8State54;

/*
 * The prefix is the verified shared object contract.  The later fields are
 * named only where the player-state evidence fixes their offsets; all other
 * bytes remain explicit padding rather than guessed semantics.
 */
typedef struct MM8PlayerRecord {
    u8 active;                 /* +0x00 */
    u8 flags;                  /* +0x01 */
    u8 state;                  /* +0x02 */
    u8 transition;             /* +0x03 */
    u8 physics_flags;          /* +0x04 */
    u8 visible;                /* +0x05 */
    u8 type;                   /* +0x06 */
    u8 subtype;                /* +0x07 */
    void *owner;               /* +0x08 */
    MM8FixedPoint x;           /* +0x0c */
    MM8FixedPoint y;           /* +0x10 */
    s32 x_velocity;            /* +0x14 */
    s32 y_velocity;            /* +0x18 */
    s32 x_acceleration;        /* +0x1c */
    s32 y_acceleration;        /* +0x20 */
    u8 collision_flags;        /* +0x24 */
    u8 orientation;            /* +0x25 */
    u8 animation_selector;     /* +0x26 */
    u8 animation_group;        /* +0x27 */
    u32 animation_cursor;      /* +0x28 */
    u8 animation_padding[2];   /* +0x2c */
    s16 animation_frame;       /* +0x2e */
    u8 animation_index;        /* +0x30 */
    u8 animation_timer;        /* +0x31 */
    u8 animation_subtimer;     /* +0x32 */
    u8 animation_flags;       /* +0x33 */
    u8 unknown_34[0x0f];       /* +0x34 */
    u8 lifecycle_43;           /* +0x43 */
    u8 unknown_44[0x0c];       /* +0x44 */
    s32 y_floor;               /* +0x50 */
    MM8State54 state_54;       /* +0x54 */
    u16 input;                 /* +0x58 */
    u8 unknown_5a[0x0c];       /* +0x5a */
    u8 motion_flags;           /* +0x66 */
    u8 unknown_67[0x11];       /* +0x67 */
    u8 cleanup_78;             /* +0x78 */
    u8 unknown_79[0x03];       /* +0x79 */
    u8 mode_7c;                /* +0x7c */
    u8 unknown_7d[0x0d];       /* +0x7d */
    u8 action_8a;              /* +0x8a */
    u8 unknown_8b[0x0a];       /* +0x8b */
    u8 state_95;               /* +0x95 */
    u8 unknown_96[0x0b];       /* +0x96 */
    u8 guard_a1;               /* +0xa1 */
} MM8PlayerRecord;

extern MM8PlayerRecord *DAT_801b2980;
extern volatile u8 DAT_801b2949;
extern volatile u8 DAT_801c3351;

extern u16 DAT_801b2954;
extern u16 DAT_801b28ec;
extern u16 DAT_801b28ee;
extern u16 DAT_801b28f0;
extern u16 DAT_801b28f2;
extern u16 DAT_801b28f4;
extern u16 DAT_801b28f6;
extern u16 DAT_801b28f8;
extern u16 DAT_8015e294;
extern u16 DAT_8015e296;
extern u16 DAT_8015e298;

void FUN_801019d0(void);
void FUN_80104c34(MM8PlayerRecord *record);
void FUN_80104c58(MM8PlayerRecord *record);
void FUN_801048dc(MM8PlayerRecord *record, int animation, u8 timer);
void FUN_801049c0(MM8PlayerRecord *record);
void FUN_8010e7f8(void);
void FUN_8010f300(MM8PlayerRecord *record);
int FUN_8010f3d0(MM8PlayerRecord *record);
void FUN_8010f570(MM8PlayerRecord *record);
void FUN_8010f634(MM8PlayerRecord *record);
int FUN_80107204(int x, int y);
int FUN_801076cc(MM8PlayerRecord *source, MM8PlayerRecord *target);
void FUN_80110344(MM8PlayerRecord *record, int state);
void FUN_80110398(MM8PlayerRecord *record, int state);
void FUN_80110b3c(MM8PlayerRecord *record);
void FUN_80110c78(MM8PlayerRecord *record);
void FUN_80110810(MM8PlayerRecord *record);
void FUN_800fd100(int mode);
void FUN_8010c930(MM8PlayerRecord *record);
void FUN_8010ca04(MM8PlayerRecord *record);

typedef char MM8Player_pointer_must_be_32_bit[(sizeof(void *) == 4) ? 1 : -1];
typedef char MM8Player_size_covers_known_fields[(sizeof(MM8PlayerRecord) >= 0xa2) ? 1 : -1];
typedef char MM8Player_alignment_must_be_word_aligned[(sizeof(MM8PlayerRecord) % 4 == 0) ? 1 : -1];

#endif
