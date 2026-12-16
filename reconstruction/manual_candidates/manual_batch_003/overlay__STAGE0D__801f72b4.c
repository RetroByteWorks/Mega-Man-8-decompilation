/* Assembly-guided manual reconstruction; copy two linked short fields. */
typedef unsigned short u16;
typedef struct LinkedState LinkedState;
struct LinkedState {
  unsigned char pad0[0xe];
  u16 field_e;
  unsigned char pad12[2];
  u16 field_12;
};
typedef struct StateWithLink StateWithLink;
struct StateWithLink {
  unsigned char pad0[0xe];
  u16 field_e;
  unsigned char pad10[2];
  u16 field_12;
  unsigned char pad14[0x3c];
  LinkedState *link;
};
void FUN_801f72b4(StateWithLink *object)
{
  object->field_e = object->link->field_e;
  object->field_12 = object->link->field_12;
}
