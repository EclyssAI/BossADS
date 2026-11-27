# QA — final.mp4 — **FAIL**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 10.0, "expected": 10.0}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.1, "true_peak_dbtp": -1.7, "lra": 1.7, "tail_rms_db": -45.2}` |
| G5_motion | FAIL | `{"mechanical_ratio": 0.432, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 3, "ease-in-out": 1, "ease-out (front-loaded)": 3, "linear/mechanical": 3}}` |
| G4_sync | PASS | `{"tolerance_ms": 34.3, "hits": [{"t": 5.0, "kind": "contact", "visual_t": 5.033, "audio_onset_t": 5.01, "visual_off_ms": 33.3, "audio_off_ms": 9.7}, {"t": 8.4, "kind": "contact", "visual_t": 8.4, "audio_onset_t": 8.417, "visual_off_ms": 0.0, "audio_off_ms": 17.2}]}` |
| G6_ending | PASS | `{"last_frame_luma": 38.4, "end_still_s": 0.0}` |
