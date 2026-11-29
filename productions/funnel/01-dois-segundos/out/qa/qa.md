# QA — final.mp4 — **PASS**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 25.5, "expected": 25.5}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.2, "true_peak_dbtp": -1.9, "lra": 5.4, "tail_rms_db": -38.5}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.0, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 5, "ease-in-out": 8, "ease-out (front-loaded)": 7}}` |
| G4_sync | PASS | `{"tolerance_ms": 34.3, "hits": [{"t": 2.4333, "kind": "contact", "visual_t": 2.433, "audio_onset_t": 2.444, "visual_off_ms": 0.0, "audio_off_ms": 10.6}, {"t": 2.6667, "kind": "appear", "visual_t": 2.667, "audio_onset_t": 2.676, "visual_off_ms": -0.0, "audio_off_ms": 9.4}, {"t": 18.4, "kind": "contact", "visual_t": 18.4, "audio_onset_t": 18.413, "visual_off_ms": 0.0, "audio_off_ms": 13.4}]}` |
| G6_ending | PASS | `{"last_frame_luma": 61.4, "end_still_s": 0.0}` |
| G8_soft_ending | PASS | `{"tail_motion": 0.924, "last_100ms_db": -60.4, "audio_decays": true}` |
