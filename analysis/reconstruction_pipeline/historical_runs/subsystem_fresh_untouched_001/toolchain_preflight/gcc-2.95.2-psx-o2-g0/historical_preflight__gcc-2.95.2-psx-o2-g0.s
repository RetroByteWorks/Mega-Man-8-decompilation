	.file	1 "/tmp/mm8-historical-stage/gcc-2.95.2-psx-o2-g0/historical_preflight__gcc-2.95.2-psx-o2-g0/historical_preflight__gcc-2.95.2-psx-o2-g0.c"
gcc2_compiled.:
__gnu_compiled_c:
	.text
	.align	2
	.globl	FUN_800f7fc4
	.ent	FUN_800f7fc4
FUN_800f7fc4:
	.frame	$sp,24,$31		# vars= 0, regs= 2/0, args= 16, extra= 0
	.mask	0x80010000,-4
	.fmask	0x00000000,0
	subu	$sp,$sp,24
	sw	$16,16($sp)
	move	$16,$0
	sw	$31,20($sp)
$L5:
	.set	noreorder
	.set	nomacro
	jal	FUN_800f7f58
	move	$4,$16
	.set	macro
	.set	reorder

	addu	$16,$16,1
	sltu	$2,$16,4
	bne	$2,$0,$L5
	lw	$31,20($sp)
	lw	$16,16($sp)
	#nop
	.set	noreorder
	.set	nomacro
	j	$31
	addu	$sp,$sp,24
	.set	macro
	.set	reorder

	.end	FUN_800f7fc4
