# Reconstruction failure audit

Historical queue validation: 1,600 rows were produced. Each profile compiled 398/400 candidates and failed on the same two functions (`main:MAIN:800f7ecc` and `main:MAIN:801189b0`). These are source typing/decompiler-export failures, not evidence of a compiler-version mismatch.

The 15 historical matches are now tracked in a hand-authored assembly-guided batch. Raw-byte status is recorded separately in `historical_verified_raw_audit.csv`; canonical historical status is not promoted when raw comparison disagrees.

Source classification counts:

- `generated-candidate-with-logic`: 370
- `manual-assembly-guided`: 17
- `placeholder-like`: 13

## Selected cases (10)

### 1. `main:MAIN:8010179c` (modern-matching)
- Source class: **manual-assembly-guided** — hand-authored from target assembly; not an export adaptation
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/main__MAIN__8010179c.c`
- Target assembly: `exports/asm/8010179c.asm`
- Modern status: `matching`, compile `0`, object `0`, ratio `1.0000`, first difference ``
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/main__MAIN__8010179c/compile.log`; first line: ``

Target assembly excerpt:
```asm
8010179c  jr ra
801017a0  _nop

```

Candidate C excerpt:
```c
/* Assembly-guided manual reconstruction: jr ra; nop. */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);

void FUN_8010179c(void)
{
}



```

Modern compiler output excerpt:
```asm
	.file	1 "main__MAIN__8010179c.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_8010179c
	.set	nomips16
	.set	nomicromips
	.ent	FUN_8010179c
	.type	FUN_8010179c, @function
FUN_8010179c:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	jr	$31
	nop

	.set	macro
	.set	reorder
	.end	FUN_8010179c
	.size	FUN_8010179c, .-FUN_8010179c
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 2. `main:MAIN:8011ee14` (modern-nonmatching-wave1)
- Source class: **generated-candidate-with-logic** — adapted decompiler export; semantic equivalence remains unproven
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/main__MAIN__8011ee14.c`
- Target assembly: `exports/asm/8011ee14.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.8571`, first difference `0`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/main__MAIN__8011ee14/compile.log`; first line: ``
- Exact canonical mismatch context: `target[0:3]=['oriv0,zero,0x2', 'sba1,0xc(a0)', 'jrra'] candidate[0:3]=['sba1,0xc(a0)', 'jrra', 'sbv0,0x0(a0)']`

Target assembly excerpt:
```asm
8011ee14  ori v0,zero,0x2
8011ee18  sb a1,0xc(a0)
8011ee1c  jr ra
8011ee20  _sb v0,0x0(a0)

```

Candidate C excerpt:
```c
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: exports/c/8011ee14.c */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);

void FUN_8011ee14(undefined1 *param_1,undefined1 param_2)

{
  param_1[0xc] = param_2;
  *param_1 = 2;
  return;
}



```

Modern compiler output excerpt:
```asm
	.file	1 "main__MAIN__8011ee14.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_8011ee14
	.set	nomips16
	.set	nomicromips
	.ent	FUN_8011ee14
	.type	FUN_8011ee14, @function
FUN_8011ee14:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	li	$2,2			# 0x2
	sb	$5,12($4)
	jr	$31
	sb	$2,0($4)

	.set	macro
	.set	reorder
	.end	FUN_8011ee14
	.size	FUN_8011ee14, .-FUN_8011ee14
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 3. `main:MAIN:800f7ecc` (modern-compile-blocked-wave2)
- Source class: **manual-assembly-guided** — hand-authored from target assembly; not an export adaptation
- Candidate C: `reconstruction/campaign_candidates/campaign_wave_002/main__MAIN__800f7ecc.c`
- Target assembly: ``
- Modern status: `not-run`, compile `1`, object ``, ratio `0.0000`, first difference ``
- Historical 2.95.2 status: compile `1`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/campaign_wave_002/main__MAIN__800f7ecc/compile.log`; first line: `./reconstruction/campaign_candidates/campaign_wave_002/main__MAIN__800f7ecc.c: In function ‘FUN_800f7ecc’:`

Target assembly excerpt:
```asm
800f7ecc  addiu sp,sp,-0x18
800f7ed0  lui v1,0x8020
800f7ed4  lw v1,-0x3f00(v1)
800f7ed8  ori v0,zero,0x1
800f7edc  sw ra,0x10(sp)
800f7ee0  sh a0,0x2(v1)
800f7ee4  lui a0,0xff00
800f7ee8  jal 0x800d66d4
800f7eec  _sh v0,0x0(v1)
800f7ef0  lw ra,0x10(sp)
800f7ef4  addiu sp,sp,0x18
800f7ef8  jr ra
800f7efc  _nop

```

Candidate C excerpt:
```c
/* Assembly-guided manual reconstruction of the thread-control record. */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);
typedef struct {
  unsigned short state;
  unsigned short parameter;
} ThreadControl;

extern ThreadControl *DAT_801fc100;
extern void ChangeTh(int mode);

void FUN_800f7ecc(unsigned short parameter)
{
  ThreadControl *control = DAT_801fc100;
  control->parameter = parameter;
  control->state = 1;
  ChangeTh(0xff000000);
}



```

Modern compiler output excerpt:
```asm
./reconstruction/campaign_candidates/campaign_wave_002/main__MAIN__800f7ecc.c: In function ‘FUN_800f7ecc’:
./reconstruction/campaign_candidates/campaign_wave_002/main__MAIN__800f7ecc.c:24:10: warning: assignment to ‘undefined2 *’ {aka ‘short unsigned int *’} from ‘unsigned char’ makes pointer from integer without a cast [-Wint-conversion]
   24 |   puVar1 = DAT_801fc100;
      |          ^
./reconstruction/campaign_candidates/campaign_wave_002/main__MAIN__800f7ecc.c:25:15: error: subscripted value is neither array nor pointer nor vector
   25 |   DAT_801fc100[1] = param_1;
      |               ^
./reconstruction/campaign_candidates/campaign_wave_002/main__MAIN__800f7ecc.c:27:3: warning: implicit declaration of function ‘ChangeTh’ [-Wimplicit-function-declaration]
   27 |   ChangeTh(0xff000000);
      |   ^~~~~~~~

```

### 4. `main:MAIN:80111904` (modern-canonical-mismatch)
- Source class: **generated-candidate-with-logic** — adapted decompiler export; semantic equivalence remains unproven
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/main__MAIN__80111904.c`
- Target assembly: `exports/asm/80111904.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.4444`, first difference `0`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/main__MAIN__80111904/compile.log`; first line: ``
- Exact canonical mismatch context: `target[0:3]=['oriv0,zero,0x1', 'luiat,0x8016', 'sbv0,-0x1d33(at)'] candidate[0:3]=['luiv0,%hi(dat_8015e2cd)', 'sbv1,%lo(dat_8015e2cd)(v0)', 'jrra']`

Target assembly excerpt:
```asm
80111904  ori v0,zero,0x1
80111908  lui at,0x8016
8011190c  sb v0,-0x1d33(at)
80111910  jr ra
80111914  _nop

```

Candidate C excerpt:
```c
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: exports/c/80111904.c */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);
volatile unsigned char DAT_8015e2cd;

void FUN_80111904(void)

{
  DAT_8015e2cd = 1;
  return;
}



```

Modern compiler output excerpt:
```asm
	.file	1 "main__MAIN__80111904.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_80111904
	.set	nomips16
	.set	nomicromips
	.ent	FUN_80111904
	.type	FUN_80111904, @function
FUN_80111904:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	lui	$2,%hi(DAT_8015e2cd)
	li	$3,1			# 0x1
	sb	$3,%lo(DAT_8015e2cd)($2)
	jr	$31
	nop

	.set	macro
	.set	reorder
	.end	FUN_80111904
	.size	FUN_80111904, .-FUN_80111904
	.globl	DAT_8015e2cd
	.section	.bss,"aw",@nobits
	.type	DAT_8015e2cd, @object
	.size	DAT_8015e2cd, 1
DAT_8015e2cd:
	.space	1
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 5. `main:MAIN:8011c4ec` (modern-canonical-mismatch)
- Source class: **generated-candidate-with-logic** — adapted decompiler export; semantic equivalence remains unproven
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/main__MAIN__8011c4ec.c`
- Target assembly: `exports/asm/8011c4ec.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.3077`, first difference `0`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/main__MAIN__8011c4ec/compile.log`; first line: ``
- Exact canonical mismatch context: `target[0:3]=['lbuv0,0x6(a0)', 'luiat,0x801c', 'adduat,at,v0'] candidate[0:3]=['lbuv1,0x6(a0)', 'luiv0,%hi(dat_801c3352)', 'addiuv0,v0,%lo(dat_801c3352)']`

Target assembly excerpt:
```asm
8011c4ec  lbu v0,0x6(a0)
8011c4f0  lui at,0x801c
8011c4f4  addu at,at,v0
8011c4f8  sb zero,0x3352(at)
8011c4fc  jr ra
8011c500  _nop

```

Candidate C excerpt:
```c
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: exports/c/8011c4ec.c */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);
volatile unsigned char DAT_801c3352;

void FUN_8011c4ec(int param_1)

{
  (&DAT_801c3352)[*(byte *)(param_1 + 6)] = 0;
  return;
}



```

Modern compiler output excerpt:
```asm
	.file	1 "main__MAIN__8011c4ec.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_8011c4ec
	.set	nomips16
	.set	nomicromips
	.ent	FUN_8011c4ec
	.type	FUN_8011c4ec, @function
FUN_8011c4ec:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	lbu	$3,6($4)
	lui	$2,%hi(DAT_801c3352)
	addiu	$2,$2,%lo(DAT_801c3352)
	addu	$2,$2,$3
	sb	$0,0($2)
	jr	$31
	nop

	.set	macro
	.set	reorder
	.end	FUN_8011c4ec
	.size	FUN_8011c4ec, .-FUN_8011c4ec
	.globl	DAT_801c3352
	.section	.bss,"aw",@nobits
	.type	DAT_801c3352, @object
	.size	DAT_801c3352, 1
DAT_801c3352:
	.space	1
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 6. `overlay:STAGE06:801e19c4` (modern-canonical-mismatch)
- Source class: **placeholder-like** — return-only body for a non-leaf target
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/overlay__STAGE06__801e19c4.c`
- Target assembly: `overlay_exports-production/STAGE06/asm/801e19c4.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.2857`, first difference `0`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/overlay__STAGE06__801e19c4/compile.log`; first line: ``
- Exact canonical mismatch context: `target[0:3]=['lhv0,0x12(a0)', 'luiv1,0x801b', 'lhv1,0x2988(v1)'] candidate[0:3]=['luiv0,%hi(_dat_801b2988)', 'lbuv0,%lo(_dat_801b2988)(v0)', 'lhv1,0x12(a0)']`

Target assembly excerpt:
```asm
801e19c4  lh v0,0x12(a0)
801e19c8  lui v1,0x801b
801e19cc  lh v1,0x2988(v1)
801e19d0  nop
801e19d4  slt v0,v0,v1
801e19d8  jr ra
801e19dc  _xori v0,v0,0x1

```

Candidate C excerpt:
```c
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: overlay_exports-production/STAGE06/c/801e19c4.c */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);
volatile unsigned char _DAT_801b2988;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

bool FUN_801e19c4(int param_1)

{
  return _DAT_801b2988 <= *(short *)(param_1 + 0x12);
}



```

Modern compiler output excerpt:
```asm
	.file	1 "overlay__STAGE06__801e19c4.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_801e19c4
	.set	nomips16
	.set	nomicromips
	.ent	FUN_801e19c4
	.type	FUN_801e19c4, @function
FUN_801e19c4:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	lui	$2,%hi(_DAT_801b2988)
	lbu	$2,%lo(_DAT_801b2988)($2)
	lh	$3,18($4)
	andi	$2,$2,0x00ff
	slt	$2,$3,$2
	jr	$31
	xori	$2,$2,0x1

	.set	macro
	.set	reorder
	.end	FUN_801e19c4
	.size	FUN_801e19c4, .-FUN_801e19c4
	.globl	_DAT_801b2988
	.section	.bss,"aw",@nobits
	.type	_DAT_801b2988, @object
	.size	_DAT_801b2988, 1
_DAT_801b2988:
	.space	1
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 7. `main:MAIN:8010373c` (modern-canonical-mismatch)
- Source class: **generated-candidate-with-logic** — adapted decompiler export; semantic equivalence remains unproven
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/main__MAIN__8010373c.c`
- Target assembly: `exports/asm/8010373c.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.1053`, first difference `0`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/main__MAIN__8010373c/compile.log`; first line: `./reconstruction/campaign_candidates/top100_wave_001/main__MAIN__8010373c.c: In function ‘FUN_8010373c’:`
- Exact canonical mismatch context: `target[0:3]=['slla0,a0,0x3', 'luiv0,0x801b', 'addiuv0,v0,0x28fc'] candidate[0:3]=['luiv1,%hi(dat_801b28fc)', 'sllv0,a0,0x3', 'addiuv1,v1,%lo(dat_801b28fc)']`

Target assembly excerpt:
```asm
8010373c  sll a0,a0,0x3
80103740  lui v0,0x801b
80103744  addiu v0,v0,0x28fc
80103748  addu a0,a0,v0
8010374c  sw zero,0x0(a0)
80103750  jr ra
80103754  _sw zero,0x4(a0)

```

Candidate C excerpt:
```c
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: exports/c/8010373c.c */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);
volatile unsigned char DAT_801b28fc;
volatile unsigned char DAT_801b2900;

void FUN_8010373c(int param_1)

{
  *(undefined4 *)(&DAT_801b28fc + param_1 * 8) = 0;
  (&DAT_801b2900)[param_1 * 2] = 0;
  return;
}



```

Modern compiler output excerpt:
```asm
	.file	1 "main__MAIN__8010373c.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_8010373c
	.set	nomips16
	.set	nomicromips
	.ent	FUN_8010373c
	.type	FUN_8010373c, @function
FUN_8010373c:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	lui	$3,%hi(DAT_801b28fc)
	sll	$2,$4,3
	addiu	$3,$3,%lo(DAT_801b28fc)
	addu	$3,$3,$2
	lui	$2,%hi(DAT_801b2900)
	sll	$4,$4,1
	addiu	$2,$2,%lo(DAT_801b2900)
	addu	$2,$2,$4
	sw	$0,0($3)
	sb	$0,0($2)
	jr	$31
	nop

	.set	macro
	.set	reorder
	.end	FUN_8010373c
	.size	FUN_8010373c, .-FUN_8010373c
	.globl	DAT_801b2900
	.section	.bss,"aw",@nobits
	.type	DAT_801b2900, @object
	.size	DAT_801b2900, 1
DAT_801b2900:
	.space	1
	.globl	DAT_801b28fc
	.type	DAT_801b28fc, @object
	.size	DAT_801b28fc, 1
DAT_801b28fc:
	.space	1
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 8. `overlay:STAGE0A:801dfa74` (modern-canonical-mismatch)
- Source class: **manual-assembly-guided** — hand-authored from target assembly; not an export adaptation
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/overlay__STAGE0A__801dfa74.c`
- Target assembly: `overlay_exports-production/STAGE0A/asm/801dfa74.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.5000`, first difference `2`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/overlay__STAGE0A__801dfa74/compile.log`; first line: ``
- Exact canonical mismatch context: `target[0:5]=['lwv1,0x4c(a0)', 'nop', 'lbua1,0x5c(v1)', 'nop', 'addiuv0,a1,0x1'] candidate[0:5]=['lwv1,0x4c(a0)', 'nop', 'lbv0,0x5c(v1)', 'nop', 'addiua1,v0,0x1']`

Target assembly excerpt:
```asm
801dfa74  lw v1,0x4c(a0)
801dfa78  nop
801dfa7c  lbu a1,0x5c(v1)
801dfa80  nop
801dfa84  addiu v0,a1,0x1
801dfa88  sb v0,0x5c(v1)
801dfa8c  jr ra
801dfa90  _sb a1,0x55(a0)

```

Candidate C excerpt:
```c
/* Assembly-guided manual reconstruction of the byte counter update. */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);

void FUN_801dfa74(int object)
{
  char previous;

  previous = *(char *)(*(int *)(object + 0x4c) + 0x5c);
  *(char *)(*(int *)(object + 0x4c) + 0x5c) = previous + 1;
  *(char *)(object + 0x55) = previous;
}



```

Modern compiler output excerpt:
```asm
	.file	1 "overlay__STAGE0A__801dfa74.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_801dfa74
	.set	nomips16
	.set	nomicromips
	.ent	FUN_801dfa74
	.type	FUN_801dfa74, @function
FUN_801dfa74:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	lw	$3,76($4)
	nop
	lb	$2,92($3)
	nop
	addiu	$5,$2,1
	sb	$5,92($3)
	jr	$31
	sb	$2,85($4)

	.set	macro
	.set	reorder
	.end	FUN_801dfa74
	.size	FUN_801dfa74, .-FUN_801dfa74
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 9. `overlay:STAGE03:801ddc14` (modern-canonical-mismatch)
- Source class: **placeholder-like** — return-only body for a non-leaf target
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/overlay__STAGE03__801ddc14.c`
- Target assembly: `overlay_exports-production/STAGE03/asm/801ddc14.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.2500`, first difference `0`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/overlay__STAGE03__801ddc14/compile.log`; first line: ``
- Exact canonical mismatch context: `target[0:3]=['oriv1,zero,0xc0', 'subuv1,v1,a0', 'andiv0,v1,0xff'] candidate[0:3]=['subua0,v0,a0', 'srlv0,a0,0x3', 'andiv0,v0,0x1']`

Target assembly excerpt:
```asm
801ddc14  ori v1,zero,0xc0
801ddc18  subu v1,v1,a0
801ddc1c  andi v0,v1,0xff
801ddc20  srl v0,v0,0x4
801ddc24  andi v1,v1,0x8
801ddc28  sltu v1,zero,v1
801ddc2c  addu v0,v0,v1
801ddc30  jr ra
801ddc34  _andi v0,v0,0xf

```

Candidate C excerpt:
```c
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: overlay_exports-production/STAGE03/c/801ddc14.c */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);

uint FUN_801ddc14(int param_1)

{
  return ((0xc0U - param_1 & 0xff) >> 4) + (uint)((0xc0U - param_1 & 8) != 0) & 0xf;
}



```

Modern compiler output excerpt:
```asm
	.file	1 "overlay__STAGE03__801ddc14.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_801ddc14
	.set	nomips16
	.set	nomicromips
	.ent	FUN_801ddc14
	.type	FUN_801ddc14, @function
FUN_801ddc14:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	li	$2,192			# 0xc0
	subu	$4,$2,$4
	srl	$2,$4,3
	andi	$2,$2,0x1
	srl	$4,$4,4
	addu	$2,$2,$4
	jr	$31
	andi	$2,$2,0xf

	.set	macro
	.set	reorder
	.end	FUN_801ddc14
	.size	FUN_801ddc14, .-FUN_801ddc14
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

### 10. `overlay:STAGE0B:801dd25c` (modern-canonical-mismatch)
- Source class: **placeholder-like** — return-only body for a non-leaf target
- Candidate C: `reconstruction/campaign_candidates/top100_wave_001/overlay__STAGE0B__801dd25c.c`
- Target assembly: `overlay_exports-production/STAGE0B/asm/801dd25c.asm`
- Modern status: `nonmatching`, compile `0`, object `0`, ratio `0.2500`, first difference `0`
- Historical 2.95.2 status: compile `0`; exact cause: `unavailable`
- Modern compiler output: `reconstruction/build/campaigns/top100_wave_001/overlay__STAGE0B__801dd25c/compile.log`; first line: ``
- Exact canonical mismatch context: `target[0:3]=['oriv1,zero,0xc0', 'subuv1,v1,a0', 'andiv0,v1,0xff'] candidate[0:3]=['subua0,v0,a0', 'srlv0,a0,0x3', 'andiv0,v0,0x1']`

Target assembly excerpt:
```asm
801dd25c  ori v1,zero,0xc0
801dd260  subu v1,v1,a0
801dd264  andi v0,v1,0xff
801dd268  srl v0,v0,0x4
801dd26c  andi v1,v1,0x8
801dd270  sltu v1,zero,v1
801dd274  addu v0,v0,v1
801dd278  jr ra
801dd27c  _andi v0,v0,0xf

```

Candidate C excerpt:
```c
/* Generated reconstruction candidate from an existing C export. */
/* Evidence source: overlay_exports-production/STAGE0B/c/801dd25c.c */
#define false 0
#define true 1
typedef unsigned char byte;
typedef unsigned char bool;
typedef unsigned char undefined;
typedef unsigned char undefined1;
typedef unsigned short undefined2;
typedef unsigned int undefined4;
typedef unsigned long long undefined8;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef unsigned long ulong;
typedef unsigned long long ulonglong;
typedef void (*code)(void);

uint FUN_801dd25c(int param_1)

{
  return ((0xc0U - param_1 & 0xff) >> 4) + (uint)((0xc0U - param_1 & 8) != 0) & 0xf;
}



```

Modern compiler output excerpt:
```asm
	.file	1 "overlay__STAGE0B__801dd25c.c"
	.section .mdebug.abi32
	.previous
	.nan	legacy
	.module	fp=32
	.module	nooddspreg
	.module	arch=mips1
	.text
	.align	2
	.globl	FUN_801dd25c
	.set	nomips16
	.set	nomicromips
	.ent	FUN_801dd25c
	.type	FUN_801dd25c, @function
FUN_801dd25c:
	.frame	$sp,0,$31		# vars= 0, regs= 0/0, args= 0, gp= 0
	.mask	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	li	$2,192			# 0xc0
	subu	$4,$2,$4
	srl	$2,$4,3
	andi	$2,$2,0x1
	srl	$4,$4,4
	addu	$2,$2,$4
	jr	$31
	andi	$2,$2,0xf

	.set	macro
	.set	reorder
	.end	FUN_801dd25c
	.size	FUN_801dd25c, .-FUN_801dd25c
	.ident	"GCC: (Ubuntu 12.4.0-2ubuntu1~24.04) 12.4.0"
	.section	.note.GNU-stack,"",@progbits

```

