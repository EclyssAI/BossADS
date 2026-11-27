# QA — final.mp4 — **PASS**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 19.5, "expected": 19.5}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.2, "true_peak_dbtp": -1.4, "lra": 4.1, "tail_rms_db": -49.3}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.13, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 7, "ease-out (front-loaded)": 9, "linear/mechanical": 3}}` |
| G4_sync | PASS | `{"tolerance_ms": 34.3, "hits": [{"t": 8.36, "kind": "contact", "visual_t": 8.367, "audio_onset_t": 8.371, "visual_off_ms": 6.7, "audio_off_ms": 10.8}, {"t": 12.48, "kind": "contact", "visual_t": 12.5, "audio_onset_t": 12.492, "visual_off_ms": 20.0, "audio_off_ms": 12.3}, {"t": 15.6, "kind": "contact", "visual_t": 15.6, "audio_onset_t": 15.61, "visual_off_ms": 0.0, "audio_off_ms": 9.6}]}` |
| G6_ending | PASS | `{"last_frame_luma": 50.1, "end_still_s": 0.0}` |
| G8_soft_ending | PASS | `{"tail_motion": 0.59, "last_100ms_db": -71.9, "audio_decays": true}` |
