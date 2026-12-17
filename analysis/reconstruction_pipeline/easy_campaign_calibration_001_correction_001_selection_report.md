# easy_campaign_calibration_001_correction_001

This bounded correction changes only the two byte-scan siblings from
calibration 001. The C now derives the record pointer from the scan pointer,
matching the target's observed `base + 0x52` relationship. The original
calibration sources remain preserved and are not overwritten.

Manifest: `analysis/reconstruction_pipeline/easy_campaign_calibration_001_correction_001_manifest.csv`

Historical queue: `analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_calibration_001_correction_001.csv`

Source root: `reconstruction/manual_candidates/easy_campaign_calibration_001_correction_001`
