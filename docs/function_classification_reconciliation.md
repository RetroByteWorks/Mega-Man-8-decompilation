# Function-classification reconciliation

The MM8 export inventory contains **1,459 entries**. The cross-game comparison
focuses on the **454** rows classified as `unidentified_game` in
[`reference/function_classification.csv`](../reference/function_classification.csv).
The earlier audit reported **474 remaining unidentified functions** because it
used a broader unresolved bucket. The difference is intentional and is fully
accounted for below.

## Complete inventory accounting

| Inventory bucket | Classification(s) | Count | Included in X4 comparison? |
|---|---|---:|---|
| Confirmed game target set | `unidentified_game` | **454** | Yes |
| Other unresolved SDK entries | `unidentified_sdk_internal` | 12 | No: SDK/system region |
| RAM/function-analysis artifacts | `ram_noncode` | 8 | No: outside file-backed executable |
| **Broad remaining-unidentified total** | 454 + 12 + 8 | **474** | 454 rows compared |
| Sony Psy-Q SDK/system library | `sony_psyq_sdk` | 779 | No |
| BIOS wrappers | `bios_wrapper` | 43 | No |
| Synthetic GTE entries | `synthetic_gte` | 153 | No |
| Compiler/runtime utilities | `compiler_runtime` | 4 | No |
| Startup/linker functions | `startup` | 4 | No |
| Confirmed game function | `confirmed_game` | 1 | No: already identified |
| Malformed/non-code artifact | `malformed_noncode` | 1 | No |
| **Already classified / excluded total** | — | **985** | — |
| **Grand total** | — | **1,459** | — |

The arithmetic is:

```text
1,459 = 454 unidentified game
       + 12 unidentified SDK-internal
       + 8 RAM artifacts
       + 985 already classified/excluded

474 broad unresolved = 454 game + 12 SDK-internal + 8 RAM artifacts
```

## Export and comparison coverage

- `exports/functions.csv`: 1,459 inventory rows; no duplicate addresses.
- Exported C files: 1,459.
- Exported assembly files: 1,459.
- Reported export failures: 0.
- Empty assembly files: 162 expected anomalies: 153 synthetic GTE entries, 8
  RAM artifacts, and one malformed/linker artifact.
- Comparison CSV rows: 454, one for every and only every
  `unidentified_game` row.
- X4 code reference used for candidate generation: 3,704 parsed functions from
  matching/nonmatching game assembly, after excluding X4 data and `psxsdk`.

The comparison did not reduce the unresolved count. Its `confirmed`, `high`,
and `medium` labels are research hypotheses about correspondence to X4
behavior; they do not rename or reclassify MM8 inventory entries. Therefore the
baseline remains **454 unidentified game functions** and **474 broad remaining
unidentified functions**.

## Classification policy

The comparison deliberately keeps these distinctions:

1. An exact normalized instruction sequence can support a confirmed
   algorithmic correspondence, as with `0x8010582c` and X4 `MakeObject`.
2. Different field offsets prevent assuming a shared structure, as with
   `0x80104c34` and X4 `move_object`.
3. Similar subsystem behavior without exact control flow is medium or low
   evidence only.
4. A generic or ambiguous return-only body is not assigned a speculative X4
   name.

No original binary, exported C/assembly file, Ghidra database, or X4 repository
file was modified.
