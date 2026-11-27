# QA — final.mp4 — **PASS**

| Gate | Result | Details |
|---|---|---|
| G1_format | PASS | `{"w": 1080, "h": 1920, "fps": 30.0, "duration": 16.0, "expected": 16.0}` |
| G2_integrity | PASS | `{"unplanned_black": [], "unplanned_freeze": []}` |
| G3_loudness | PASS | `{"integrated_lufs": -14.1, "true_peak_dbtp": -1.8, "lra": 2.8, "tail_rms_db": -45.9}` |
| G5_motion | PASS | `{"mechanical_ratio": 0.0, "unplanned_stills_over_1s": [], "shape_histogram": {"ease-in (back-loaded)": 2, "ease-in-out": 3, "ease-out (front-loaded)": 14}}` |
| G4_sync | PASS | `{"tolerance_ms": 34.3, "hits": [{"t": 3.0, "kind": "cut", "visual_t": 3.0, "audio_onset_t": 3.007, "visual_off_ms": 0.0, "audio_off_ms": 7.0}, {"t": 5.5, "kind": "appear", "visual_t": 5.533, "audio_onset_t": 5.515, "visual_off_ms": 33.3, "audio_off_ms": 14.7}, {"t": 8.0, "kind": "contact", "visual_t": 8.0, "audio_onset_t": 8.017, "visual_off_ms": 0.0, "audio_off_ms": 16.7}, {"t": 10.5, "kind": "contact", "visual_t": 10.5, "audio_onset_t": 10.519, "visual_off_ms": 0.0, "audio_off_ms": 18.6}]}` |
| G7_beat_grid | PASS | `{"cuts": 10, "cuts_on_half_beat_ratio": 0.9, "offsets_ms": [-16.7, 0.0, 0.0, 16.7, 0.0, 0.0, 16.7, 16.7, 16.7, 116.7]}` |
| G6_ending | PASS | `{"last_frame_luma": 91.9, "end_still_s": 0.0}` |
| G8_soft_ending | PASS | `{"tail_motion": 23.057, "last_100ms_db": -65.4, "audio_decays": true}` |
