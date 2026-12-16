#ifndef MM8_DISPATCH_TYPES_H
#define MM8_DISPATCH_TYPES_H

typedef unsigned char u8;
typedef void (*MM8Callback)(void);

typedef struct MM8DispatchObject {
    u8 field_00;
    u8 selector_01;
    u8 selector_02;
    u8 selector_03;
    u8 selector_04;
    u8 reserved_05[2];
    u8 selector_07;
} MM8DispatchObject;

extern void FUN_80105864(void);
extern MM8Callback DAT_801dc050[];
extern MM8Callback DAT_801dc108[];
extern MM8Callback DAT_801e26f8[];
extern MM8Callback DAT_801e2770[];
extern MM8Callback DAT_801e2794[];
extern MM8Callback DAT_801e2890[];
extern MM8Callback DAT_801e2948[];
extern MM8Callback DAT_801e2950[];
extern MM8Callback DAT_801e2960[];
extern MM8Callback DAT_801e2980[];
extern MM8Callback DAT_801e2998[];
extern MM8Callback DAT_801e66e8[];
extern MM8Callback DAT_801e6838[];
extern MM8Callback DAT_801e6ae0[];
extern MM8Callback DAT_801e6b00[];
extern MM8Callback DAT_801e6bf4[];
extern MM8Callback DAT_801e6c1c[];
extern MM8Callback DAT_801e6c4c[];
extern MM8Callback DAT_801e6c78[];
extern MM8Callback DAT_801e6c84[];
extern MM8Callback DAT_801e6ec8[];
extern MM8Callback DAT_801e6ed8[];
extern MM8Callback DAT_801e6ee4[];
extern MM8Callback DAT_801e6ef8[];
extern MM8Callback DAT_801e6f0c[];
extern MM8Callback DAT_801e6f60[];
extern MM8Callback DAT_801e6fa4[];
extern MM8Callback DAT_801e84dc[];
extern MM8Callback DAT_801e8528[];
extern MM8Callback DAT_801e8538[];
extern MM8Callback DAT_801e8540[];
extern MM8Callback DAT_801e86e0[];
extern MM8Callback DAT_801e86ec[];
extern MM8Callback DAT_801e8704[];
extern MM8Callback DAT_801e87d4[];
extern MM8Callback DAT_801e8854[];
extern MM8Callback DAT_801e8864[];
extern MM8Callback DAT_801e88cc[];
extern MM8Callback DAT_801e8a1c[];
extern MM8Callback DAT_801e8a58[];

#endif
