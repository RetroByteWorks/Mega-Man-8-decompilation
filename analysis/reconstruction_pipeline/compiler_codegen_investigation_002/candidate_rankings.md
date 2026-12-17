# GCC 2.7.2 code-generation candidate ranking

The 415-row verified ledger is excluded from 821 unique nonmatching identities. Rows are deduplicated by module/address identity and scored from the best available local GCC 2.7.2 report. Tooling-only local-branch relocation and constant-materialization rows receive zero source-correction credit.

## Counts

- `branch-delay-scheduling`: 61 identities; potential source-resolvable differences credited: 61
- `call-delay-slot`: 24 identities; potential source-resolvable differences credited: 24
- `constant-materialization`: 445 identities; potential source-resolvable differences credited: 0
- `general-codegen`: 269 identities; potential source-resolvable differences credited: 0
- `insufficient-token-evidence`: 20 identities; potential source-resolvable differences credited: 0
- `local-branch-relocation`: 2 identities; potential source-resolvable differences credited: 0

## Top 25

1. `main:MAIN:801061dc` — `branch-delay-scheduling`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
2. `main:MAIN:80104a40` — `branch-delay-scheduling`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
3. `overlay:STAGE00:801dfe30` — `branch-delay-scheduling`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
4. `overlay:STAGE00:801e06c0` — `branch-delay-scheduling`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
5. `overlay:STAGE04:801dd734` — `branch-delay-scheduling`, 8 estimated instruction differences, 1 potentially resolvable by the tested pattern.
6. `overlay:STAGE06:801da668` — `branch-delay-scheduling`, 8 estimated instruction differences, 1 potentially resolvable by the tested pattern.
7. `overlay:STAGE0C:801da194` — `branch-delay-scheduling`, 8 estimated instruction differences, 1 potentially resolvable by the tested pattern.
8. `main:MAIN:80120d80` — `branch-delay-scheduling`, 10 estimated instruction differences, 1 potentially resolvable by the tested pattern.
9. `overlay:STAGE05:801e5770` — `branch-delay-scheduling`, 8 estimated instruction differences, 1 potentially resolvable by the tested pattern.
10. `overlay:STAGE08:801def8c` — `branch-delay-scheduling`, 10 estimated instruction differences, 1 potentially resolvable by the tested pattern.
11. `overlay:STAGE0D:801edbac` — `branch-delay-scheduling`, 10 estimated instruction differences, 1 potentially resolvable by the tested pattern.
12. `main:MAIN:8010559c` — `branch-delay-scheduling`, 1 estimated instruction differences, 1 potentially resolvable by the tested pattern.
13. `main:MAIN:80105628` — `branch-delay-scheduling`, 1 estimated instruction differences, 1 potentially resolvable by the tested pattern.
14. `main:MAIN:801057b0` — `branch-delay-scheduling`, 1 estimated instruction differences, 1 potentially resolvable by the tested pattern.
15. `overlay:STAGE01:801db228` — `branch-delay-scheduling`, 2 estimated instruction differences, 1 potentially resolvable by the tested pattern.
16. `overlay:STAGE0A:801da764` — `branch-delay-scheduling`, 2 estimated instruction differences, 1 potentially resolvable by the tested pattern.
17. `overlay:STAGE03:801e38d0` — `branch-delay-scheduling`, 3 estimated instruction differences, 1 potentially resolvable by the tested pattern.
18. `overlay:STAGE0D:801df010` — `branch-delay-scheduling`, 3 estimated instruction differences, 1 potentially resolvable by the tested pattern.
19. `overlay:STAGE03:801e3794` — `branch-delay-scheduling`, 4 estimated instruction differences, 1 potentially resolvable by the tested pattern.
20. `overlay:STAGE0D:801deed4` — `branch-delay-scheduling`, 4 estimated instruction differences, 1 potentially resolvable by the tested pattern.
21. `overlay:STAGE08:801da2ec` — `call-delay-slot`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
22. `overlay:stage06:801e087c` — `call-delay-slot`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
23. `overlay:STAGE02:801e0e10` — `call-delay-slot`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
24. `overlay:STAGE04:801e3590` — `call-delay-slot`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
25. `overlay:STAGE05:801e24f4` — `call-delay-slot`, 5 estimated instruction differences, 1 potentially resolvable by the tested pattern.
