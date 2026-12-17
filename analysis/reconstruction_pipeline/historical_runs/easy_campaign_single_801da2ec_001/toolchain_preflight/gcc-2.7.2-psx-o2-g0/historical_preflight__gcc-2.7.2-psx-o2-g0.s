	.file	1 "/tmp/mm8-historical-stage/gcc-2.7.2-psx-o2-g0/historical_preflight__gcc-2.7.2-psx-o2-g0/historical_preflight__gcc-2.7.2-psx-o2-g0.c"

 # GNU C 2.7.2 [AL 1.1, MM 40] Sony Playstation compiled by GNU C

 # Cc1 defaults:
 # -mgas -msoft-float

 # Cc1 arguments (-G value = 0, Cpu = R3000, ISA = 1):
 # -G0 -quiet -dumpbase -O2 -o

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
$L4:
	.set	noreorder
	.set	nomacro
	jal	FUN_800f7f58
	move	$4,$16
	.set	macro
	.set	reorder

	addu	$16,$16,1
	sltu	$2,$16,4
	bne	$2,$0,$L4
	lw	$31,20($sp)
	lw	$16,16($sp)
	addu	$sp,$sp,24
	j	$31
	.end	FUN_800f7fc4
