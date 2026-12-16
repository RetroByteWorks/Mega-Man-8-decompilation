/* Assembly-guided manual reconstruction; shared object selector layout. */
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
