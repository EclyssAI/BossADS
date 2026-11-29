# QA — final.mp4 — **PASS**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 17.6, "expected": 17.6}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.3, "true_peak_dbtp": -2.2, "lra": 3.4, "tail_rms_db": -45.6}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.054, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 5, "ease-in-out": 2, "ease-out (front-loaded)": 12, "linear/mechanical": 1}}` |
| G4_sync | PASS | `{"tolerance_ms": 34.3, "hits": [{"t": 8.36, "kind": "contact", "visual_t": 8.367, "audio_onset_t": 8.371, "visual_off_ms": 6.7, "audio_off_ms": 10.8}, {"t": 12.48, "kind": "contact", "visual_t": 12.5, "audio_onset_t": 12.487, "visual_off_ms": 20.0, "audio_off_ms": 6.5}, {"t": 15.72, "kind": "contact", "visual_t": 15.7, "audio_onset_t": 15.726, "visual_off_ms": -20.0, "audio_off_ms": 5.7}]}` |
| G6_ending | PASS | `{"last_frame_luma": 50.9, "end_still_s": 0.0}` |
| G8_soft_ending | PASS | `{"tail_motion": 0.581, "last_100ms_db": -65.1, "audio_decays": true}` |
