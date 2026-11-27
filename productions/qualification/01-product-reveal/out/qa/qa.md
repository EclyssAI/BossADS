# QA — final.mp4 — **FAIL**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 10.0, "expected": 10.0}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.2, "true_peak_dbtp": -1.2, "lra": 9.3, "tail_rms_db": -35.0}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.0, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 3, "ease-in-out": 1, "ease-out (front-loaded)": 4}}` |
| G4_sync | FAIL | `{"tolerance_ms": 34.3, "hits": [{"t": 3.0, "kind": "contact", "visual_t": 3.0, "audio_onset_t": 3.007, "visual_off_ms": 0.0, "audio_off_ms": 7.0}, {"t": 5.4, "kind": "appear", "visual_t": 5.433, "audio_onset_t": 5.41, "visual_off_ms": 33.3, "audio_off_ms": 10.2}, {"t": 8.4, "kind": "contact", "visual_t": 8.267, "audio_onset_t": 8.382, "visual_off_ms": -133.3, "audio_off_ms": -17.6}]}` |
| G6_ending | PASS | `{"last_frame_luma": 210.3, "end_still_s": 0.0}` |
