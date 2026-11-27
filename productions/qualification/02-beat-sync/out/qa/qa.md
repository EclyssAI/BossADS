# QA — final.mp4 — **FAIL**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 15.0, "expected": 15.0}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.2, "true_peak_dbtp": -1.7, "lra": 9.1, "tail_rms_db": -21.9}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.0, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 3, "ease-in-out": 3, "ease-out (front-loaded)": 22}}` |
| G4_sync | PASS | `{"tolerance_ms": 34.3, "hits": [{"t": 4.0, "kind": "cut", "visual_t": 4.0, "audio_onset_t": 4.005, "visual_off_ms": 0.0, "audio_off_ms": 5.4}, {"t": 8.0, "kind": "cut", "visual_t": 8.0, "audio_onset_t": 8.011, "visual_off_ms": 0.0, "audio_off_ms": 10.9}, {"t": 12.0, "kind": "appear", "visual_t": 12.0, "audio_onset_t": 12.011, "visual_off_ms": 0.0, "audio_off_ms": 10.5}, {"t": 14.0, "kind": "cut", "visual_t": 14.0, "audio_onset_t": 13.978, "visual_off_ms": 0.0, "audio_off_ms": -21.6}]}` |
| G7_beat_grid | FAIL | `{"cuts": 15, "cuts_on_half_beat_ratio": 0.867, "offsets_ms": [-66.7, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -100.0]}` |
| G6_ending | PASS | `{"last_frame_luma": 215.1, "end_still_s": 0.0}` |
