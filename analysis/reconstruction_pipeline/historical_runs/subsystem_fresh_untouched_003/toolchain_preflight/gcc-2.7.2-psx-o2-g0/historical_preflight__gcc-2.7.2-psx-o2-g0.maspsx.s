
.file	1 "/tmp/mm8-historical-stage/gcc-2.7.2-psx-o2-g0/historical_preflight__gcc-2.7.2-psx-o2-g0/historical_preflight__gcc-2.7.2-psx-o2-g0.c"




gcc2_compiled.:
__gnu_compiled_c:
.text
.align	2
.globl	FUN_800f7fc4
.ent	FUN_800f7fc4
.set	noreorder
FUN_800f7fc4:
.frame	$sp,24,$31		# vars= 0, regs= 2/0, args= 16, extra= 0
.mask	0x80010000,-4
.fmask	0x00000000,0
subu	$sp,$sp,24
sw	$16,16($sp)
addu	$16,$0,$zero
sw	$31,20($sp)
$L4:
jal	FUN_800f7f58
addu	$4,$16,$zero

addu	$16,$16,1
sltu	$2,$16,4
bne	$2,$0,$L4
nop  # DEBUG: branch/jump
lw	$31,20($sp)
#nop # DEBUG: 'lw	$16,16($sp)' does not load from $31
lw	$16,16($sp)
#nop # DEBUG: 'addu	$sp,$sp,24' does not load from $16
addu	$sp,$sp,24
j	$31
nop  # DEBUG: branch/jump
.end	FUN_800f7fc4
