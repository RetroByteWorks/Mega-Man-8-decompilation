# easy_campaign_family_0299_001_correction_001

This correction changes only the two F0299 parent sources. It expresses the
zero-value path separately from the high-bit comparison so the constant mask
is introduced after the first branch, matching the historical GCC evidence.
The parent sources and historical result namespace remain preserved.

Manifest: `analysis/reconstruction_pipeline/easy_campaign_family_0299_001_correction_001_manifest.csv`

Historical queue: `analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0299_001_correction_001.csv`

Source root: `reconstruction/manual_candidates/easy_campaign_family_0299_001_correction_001`
