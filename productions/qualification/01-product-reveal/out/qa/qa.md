# QA — final.mp4 — **FAIL**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 10.0, "expected": 10.0}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.3, "true_peak_dbtp": -2.6, "lra": 9.4, "tail_rms_db": -29.1}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.0, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 2, "ease-out (front-loaded)": 4}}` |
| G4_sync | FAIL | `{"tolerance_ms": 34.3, "hits": [{"t": 3.0, "kind": "contact", "visual_t": 3.0, "audio_onset_t": 3.007, "visual_off_ms": 0.0, "audio_off_ms": 7.0}, {"t": 5.4, "kind": "appear", "visual_t": 5.433, "audio_onset_t": 5.41, "visual_off_ms": 33.3, "audio_off_ms": 10.2}, {"t": 8.55, "kind": "contact", "visual_t": 8.4, "audio_onset_t": 8.528, "visual_off_ms": -150.0, "audio_off_ms": -22.5}]}` |
| G6_ending | PASS | `{"last_frame_luma": 210.2, "end_still_s": 0.0}` |
