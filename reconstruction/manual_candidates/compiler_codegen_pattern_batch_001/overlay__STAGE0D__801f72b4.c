/* Assembly-guided manual reconstruction; compiler codegen pattern batch 001.
 * Identity: overlay:STAGE0D:801f72b4.
 * Pattern hypothesis: retain the parent pointer loaded from +0x50 across two
 * field reads.  The target has one lw from +0x50; the prior source had two.
 * Strict raw and historical verification are required.
 */
typedef unsigned short undefined2;

void FUN_801f72b4(int param_1)
{
  int parent_1;

  parent_1 = *(int *)(param_1 + 0x50);
  *(undefined2 *)(param_1 + 0xe) = *(undefined2 *)(parent_1 + 0xe);
  *(undefined2 *)(param_1 + 0x12) = *(undefined2 *)(parent_1 + 0x12);
  return;
}
