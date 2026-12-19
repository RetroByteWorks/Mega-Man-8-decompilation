# Broad family correction 001 negative experiment

Audited 40 objects across 4 historical profiles. There were zero strict raw matches, zero canonical matches, 26 boundary failures, and 14 boundary-qualified nonmatches. All objects compiled and assembled; SHA-256 and relocation checks passed.

The previous and corrected objects have identical candidate SHA-256 values for 40/40 objects and identical resolved candidate SHA-256 values for 40/40. Raw mismatches remained 188 before and 188 after; instruction-count deltas were {0: 40}.

Conclusion: the explicit unsigned literal changes were normalized away by the historical compiler and yielded no instruction-level improvement. Further constant-materialization variants are suspended unless new evidence emerges.

The complete 40-row comparison is in `object_comparison.csv`.
