/* Assembly-guided manual reconstruction; shared motion x update. */
typedef struct MotionState {
  int unused[3];
  int x;
  int y;
  int dx;
  int dy;
} MotionState;
void FUN_80104d00(MotionState *state) { state->x += state->dx; }
