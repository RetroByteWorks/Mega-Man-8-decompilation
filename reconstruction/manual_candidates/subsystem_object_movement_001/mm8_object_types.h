#ifndef MM8_OBJECT_TYPES_H
#define MM8_OBJECT_TYPES_H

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

typedef struct MM8Object {
    u8 active;
    u8 state;
    u8 substate;
    u8 lifecycle;
    u8 physics_flags;
    u8 visible;
    u8 type;
    u8 subtype;
    void *owner;
    MM8FixedPoint x;
    MM8FixedPoint y;
    s32 x_velocity;
    s32 y_velocity;
    /* Confirmed by independent verified movement helpers at +0x1c/+0x20. */
    s32 x_acceleration;
    s32 y_acceleration;
    u8 collision_flags;
    u8 orientation;
    u8 animation_selector;
    u8 animation_group;
    u32 animation_cursor;
    u8 animation_padding[2];
    s16 animation_frame;
    u8 animation_index;
    u8 animation_timer;
    u8 animation_subtimer;
    u8 animation_flags;
} MM8Object;

extern u16 DAT_801d291a;
extern u16 DAT_801d291c;
extern const u8 *const *DAT_8014ff74[];
extern s8 DAT_8015c978[];
extern s8 DAT_8013845c[];
extern u32 *DAT_80138428[];

void FUN_80104b84(MM8Object *object);

/* C89-compatible negative-array checks; these fail on a wrong PSX layout. */
typedef char MM8Object_pointer_must_be_32_bit[(sizeof(void *) == 4) ? 1 : -1];
typedef char MM8Object_size_must_be_0x34[(sizeof(MM8Object) == 0x34) ? 1 : -1];

#endif
