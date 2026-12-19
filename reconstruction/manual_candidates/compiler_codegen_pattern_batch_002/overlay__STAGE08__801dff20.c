/* Assembly-guided manual reconstruction; compiler codegen pattern batch 002.
 * Identity: overlay:STAGE08:801dff20.
 * Apply the independently audited parent-pointer lifetime correction: load
 * +0x4c once and reuse the pointer across both branch results. Strict raw and
 * historical verification remain required.
 */
typedef unsigned char undefined1;
typedef unsigned char byte;

undefined1 FUN_801dff20(int param_1)
{
  int parent_1;
  undefined1 result_1;

  parent_1 = *(int *)(param_1 + 0x4c);
  if ((*(byte *)(param_1 + 0x25) & 0x40) == 0) {
    result_1 = *(undefined1 *)(parent_1 + 0x56);
  }
  else {
    result_1 = *(undefined1 *)(parent_1 + 0x57);
  }
  return result_1;
}
