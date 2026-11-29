# QA — final.mp4 — **PASS**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 16.0, "expected": 16.0}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.2, "true_peak_dbtp": -1.9, "lra": 3.4, "tail_rms_db": -45.9}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.037, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 1, "ease-in-out": 3, "ease-out (front-loaded)": 15, "linear/mechanical": 1}}` |
| G4_sync | PASS | `{"tolerance_ms": 34.3, "hits": [{"t": 3.0, "kind": "cut", "visual_t": 3.0, "audio_onset_t": 3.013, "visual_off_ms": 0.0, "audio_off_ms": 12.8}, {"t": 5.5, "kind": "appear", "visual_t": 5.533, "audio_onset_t": 5.521, "visual_off_ms": 33.3, "audio_off_ms": 20.5}, {"t": 8.0, "kind": "contact", "visual_t": 8.0, "audio_onset_t": 8.011, "visual_off_ms": 0.0, "audio_off_ms": 10.9}, {"t": 10.5, "kind": "contact", "visual_t": 10.5, "audio_onset_t": 10.507, "visual_off_ms": 0.0, "audio_off_ms": 7.0}]}` |
| G7_beat_grid | PASS | `{"cuts": 9, "cuts_on_half_beat_ratio": 1.0, "offsets_ms": [-16.7, 0.0, 0.0, 16.7, 0.0, 16.7, 16.7, 16.7, -16.7]}` |
| G6_ending | PASS | `{"last_frame_luma": 70.0, "end_still_s": 0.0}` |
| G8_soft_ending | PASS | `{"tail_motion": 3.938, "last_100ms_db": -65.4, "audio_decays": true}` |
