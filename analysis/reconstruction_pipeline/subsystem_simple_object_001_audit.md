# Simple-object 001 independent historical audit

The ten-function queue produced 40 profile rows. Four rows were raw-exact
for `MAIN:801174d4` (one function, four retained profiles); 22 rows were
genuine non-relocation instruction mismatches, 12 were genuine mismatches
with relocations, and two were blocked source compilations.

`MAIN:801174d4` is the packed-coordinate advance helper. It masks each
coordinate integer halfword with `0x1ff0` and advances it by eight. Its four
exact profile artifacts were merged into the existing ledger row, leaving the
consolidated historical baseline at exactly 55 unique functions.

The GCC 2.8.1 failures for `MAIN:8010f508` and `MAIN:80133200` are source
compile failures, not instruction mismatches. The logs fail while parsing the
staged `mm8_simple_object_types.h`; its nested `../subsystem_object_movement_001/mm8_object_types.h`
include escaped the historical staging root. The importer therefore records
`compile-failed`/`raw-blocked`, with zero profile failures and no raw match
credit. `tools/reconstruct_pipeline.py` now flattens and rewrites quoted local
include paths inside each isolated staging directory, without changing source
semantics or raw matching requirements.

After excluding the three targeted corrections, remaining candidates rank by
modern instruction sequence similarity as follows:

| rank | function | sequence ratio | best nonblocked historical raw mismatches | blocker |
|---:|---|---:|---:|---|
| 1 | `MAIN:8011efe0` | 0.5455 | 6 | initialization scheduling/register reuse |
| 2 | `MAIN:8010f548` | 0.4444 | 1 | flag-test scheduling |
| 3 | `MAIN:80133200` | 0.3158 | 8 | mode comparison/clear form; GCC 2.8.1 compile-failed |
| 4 | `MAIN:8011c34c` | 0.2778 | 13 | global relocations and branch scheduling |
| 5 | `MAIN:80103d34` | 0.1714 | 12 | indexed arithmetic and global relocations |
| 6 | `MAIN:80111ff4` | 0.1111 | 16 | global addressing and signedness |

Relocation-bearing rows remain deferred; no unresolved relocation is promoted.

The three corrections are recorded separately in
`subsystem_simple_object_001_correction_001_audit.csv`. The corrected queue
was not rerun in this environment because the historical host runtime is
blocked; its sources remain queued for the combined external run.
