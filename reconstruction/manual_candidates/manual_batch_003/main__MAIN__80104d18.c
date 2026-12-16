/* Assembly-guided manual reconstruction; shared motion y update. */
typedef struct MotionState {
  int unused[3];
  int x;
  int y;
  int dx;
  int dy;
} MotionState;
void FUN_80104d18(MotionState *state) { state->y -= state->dy; }
