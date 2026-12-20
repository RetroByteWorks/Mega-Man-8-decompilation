# Resident player structure model

Date: 2026-12-18

This is an evidence-tiered model, not a promoted reconstruction source. The
resident player base is `0x8015e23c`. It is distinct from the Pool-B object
chain rooted at `0x801b2980`.

## Confirmed or directly observed fields

| Offset | Width | Current interpretation | Evidence |
|---|---:|---|---|
| `+0x02` | unsigned byte | state-handler index | `0x8010c184` loads with `lbu` and indexes the table |
| `+0x0c` | word/long | position component used by movement path | original movement/helper disassembly |
| `+0x10` | word/long | position component used by movement path | original movement/helper disassembly |
| `+0x14` | word/long | horizontal velocity candidate | state 2 writes `+/-0x18000` |
| `+0x18` | word/long | vertical velocity or gravity-integrated component | states 0, 3, and 4 use it |
| `+0x25` | byte | facing flag | `0x80110810` writes `0` for left and `0x40` for right |
| `+0x58` | halfword | normalized controller input | `0x801019d0`, runtime address `0x8015e294` |
| `+0x68` | unsigned byte | countdown-associated alternate-selection latch | Runtime investigation 001 observed `1` on the countdown path and `80110344`/`80110398` confirm its selection and completion roles; exact gameplay semantics remain unresolved |
| `+0x69` | unsigned byte | stored base animation-selection candidate | Runtime investigation 003 observed the incoming `80110344` selector stored in the delay slot before the `+0x68`-controlled increment; it is not yet proven to supply the `80110398` completion argument |

## Working fields requiring more evidence

`+0x03`, `+0x04`, `+0x20`, `+0x33`, `+0x34`, `+0x36`, `+0x40`, `+0x42`,
`+0x43`, `+0x46`, `+0x47`, `+0x50`, `+0x54`, `+0x5c`, `+0x66`, `+0x6d`,
`+0x70`, `+0x71`, `+0x72`, `+0x78`, `+0x7a`, `+0x7b`, `+0x7c`, `+0x7f`,
`+0x8a`, `+0x8e`, `+0x8f`, `+0x90`, `+0x91`, and `+0x95` are used by the
dispatcher and helper exports. Their names remain semantic candidates only;
the offsets are more reliable than the labels.

## Helper contracts

- `0x801019d0`: controller normalization and edge publication.
- `0x8010bc48`: player execution wrapper; copies state fields, dispatches the
  object/state table, then updates animation/shape-related fields.
- `0x8010c184`: state dispatcher; state index is unsigned byte `+0x02`.
- `0x80104c34`: position integration called from state 2.
- `0x80104d68`: motion/collision helper called from state 3.
- `0x8010f3d0`: collision/motion service used by state 4; it clamps a field and
  tests collision status.
- `0x80110810`: directional facing helper.

## Pool-B correction

The previous Pool-B research remains valid for allocation, object headers,
enemy targeting, and cleanup through `0x801b2980`. It is no longer used as the
identity of the dedicated resident player structure. Any future source model
must keep these records separate until a runtime pointer equality is observed.
