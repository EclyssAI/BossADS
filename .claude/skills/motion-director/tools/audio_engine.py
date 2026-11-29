#!/usr/bin/env python3
"""Motion Director audio engine — score + SFX + mix from the central timeline.json.

Everything is synthesized (numpy/scipy), deterministic, license-clean (no samples, no paid services).
  python -I audio_engine.py <timeline.json> <out.wav>        full mix (music + sfx), -14 LUFS / -1 dBTP
  python -I audio_engine.py --sfx-library <dir>              writes the reusable SFX library as WAVs

timeline.json (only the keys used here):
  meta:  {duration, bpm, offset, key_root (MIDI, default 57=A3), seed}
  music: {sections:[{t0,t1,name,layers:[kick,hat,ohat,clap,bass,pad,arp,sub],energy:0..1}],
          chords:[[root_semitones, "min"|"maj"|"sus2"|"min7"|"maj7"], ...] (one per bar, cycles),
          gaps:[[t0,t1,dB]] (pre-hit silence), duck:[[t0,t1,dB]] (reading dips), fade_out:s, tail:s}
  sfx:   [{t, type, gain_db, dur?, pitch?, pan?, align:"peak"|"start"}]
SFX types: whoosh, swish, impact, subdrop, riser, click, tick, pop, snip, shimmer, thud, glitch, rewind
"""
import json
import os
import subprocess
import sys

import numpy as np
from scipy import signal

SR = 48000


def env_exp(n, tau_s):
    t = np.arange(n) / SR
    return np.exp(-t / max(tau_s, 1e-4))


def adsr(n, a=0.005, d=0.1, s=0.7, r=0.2):
    t = np.arange(n) / SR
    dur = n / SR
    e = np.ones(n) * s
    e[t < a] = t[t < a] / max(a, 1e-6)
    m = (t >= a) & (t < a + d)
    e[m] = 1 - (1 - s) * (t[m] - a) / max(d, 1e-6)
    rel = t > dur - r
    e[rel] *= np.clip((dur - t[rel]) / max(r, 1e-6), 0, 1)
    return e


def noise(n, rng):
    return rng.standard_normal(n)


def bp(x, lo, hi, order=2):
    sos = signal.butter(order, [max(20, lo), min(SR / 2 - 100, hi)], btype="band", fs=SR, output="sos")
    return signal.sosfilt(sos, x)


def lp(x, fc, order=2):
    sos = signal.butter(order, min(SR / 2 - 100, max(20, fc)), btype="low", fs=SR, output="sos")
    return signal.sosfilt(sos, x)


def hp(x, fc, order=2):
    sos = signal.butter(order, min(SR / 2 - 100, max(20, fc)), btype="high", fs=SR, output="sos")
    return signal.sosfilt(sos, x)


def sweep_filter(x, f_start, f_end, kind="band", q=1.5, block=256, curve="exp"):
    """time-varying filter (block-wise, state carried)."""
    out = np.zeros_like(x)
    nb = int(np.ceil(len(x) / block))
    zi = None
    for b in range(nb):
        k = b / max(1, nb - 1)
        fc = f_start * (f_end / f_start) ** k if curve == "exp" else f_start + (f_end - f_start) * k
        fc = float(np.clip(fc, 40, SR / 2 - 500))
        if kind == "band":
            lo, hi = fc / (1 + 1 / (2 * q)), fc * (1 + 1 / (2 * q))
            sos = signal.butter(2, [lo, min(hi, SR / 2 - 200)], btype="band", fs=SR, output="sos")
        elif kind == "low":
            sos = signal.butter(2, fc, btype="low", fs=SR, output="sos")
        else:
            sos = signal.butter(2, fc, btype="high", fs=SR, output="sos")
        seg = x[b * block:(b + 1) * block]
        if zi is None or zi.shape[0] != sos.shape[0]:
            zi = signal.sosfilt_zi(sos) * 0
        y, zi = signal.sosfilt(sos, seg, zi=zi)
        out[b * block:(b + 1) * block] = y
    return out


def reverb_ir(seconds=1.6, damp=3000, seed=3):
    rng = np.random.default_rng(seed)
    n = int(seconds * SR)
    ir = np.zeros((n, 2))
    for c in range(2):
        x = rng.standard_normal(n) * env_exp(n, seconds / 6.5)
        ir[:, c] = lp(x, damp)
    ir[:int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))[:, None]
    return ir / np.abs(ir).sum(axis=0).max() * 6


def stereo(x, pan=0.0, width=0.0):
    l = np.cos((pan + 1) * np.pi / 4)
    r = np.sin((pan + 1) * np.pi / 4)
    out = np.stack([x * l, x * r], axis=1) * np.sqrt(2)
    if width:
        d = int(0.011 * SR)
        out[d:, 1] = out[d:, 1] * (1 - width) + out[:-d, 1] * width
    return out


def norm(x, peak=0.9):
    m = np.abs(x).max()
    return x * (peak / m) if m > 0 else x


# ------------------------------- SFX -------------------------------------------------
def sfx(kind, dur=None, pitch=1.0, seed=11):
    rng = np.random.default_rng(seed)
    if kind == "whoosh":
        d = dur or 0.55; n = int(d * SR); x = noise(n, rng)
        y = sweep_filter(x, 300 * pitch, 4200 * pitch, "band", q=1.2)
        e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2.2
        e = e * np.linspace(0.6, 1, n)  # peak slightly late
        y = y * e
        st = np.stack([y * np.linspace(1.2, 0.6, n), y * np.linspace(0.6, 1.2, n)], axis=1)
        return norm(st, 0.8)
    if kind == "swish":  # short, bright
        d = dur or 0.22; n = int(d * SR); x = noise(n, rng)
        y = sweep_filter(x, 1500 * pitch, 7000 * pitch, "band", q=2) * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.5
        return norm(stereo(y, 0, 0.3), 0.7)
    if kind in ("impact", "thud"):
        d = dur or (1.6 if kind == "impact" else 0.5); n = int(d * SR); t = np.arange(n) / SR
        f = 38 * pitch + 110 * pitch * np.exp(-t / 0.045)
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.32 if kind == "impact" else 0.14)
        crack = hp(noise(n, rng), 1800) * env_exp(n, 0.018) * 0.6
        y = body + crack
        if kind == "impact":
            tail = lp(noise(n, rng), 900) * env_exp(n, 0.5) * 0.12
            y = y + tail
        y = np.tanh(y * 1.6)
        return norm(stereo(y, 0, 0.15), 0.95)
    if kind == "subdrop":
        d = dur or 1.2; n = int(d * SR); t = np.arange(n) / SR
        f = 30 + 55 * np.exp(-t / 0.35)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.55) * np.clip(t / 0.01, 0, 1)
        return norm(stereo(y), 0.9)
    if kind == "riser":
        d = dur or 2.0; n = int(d * SR); t = np.arange(n) / SR
        x = noise(n, rng)
        y = sweep_filter(x, 250, 9000, "band", q=1.0) * (t / d) ** 2.2
        tone = np.sin(2 * np.pi * np.cumsum(200 * pitch * (1 + 3 * (t / d) ** 2)) / SR) * (t / d) ** 3 * 0.25
        y = y + tone
        y[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))  # hard stop = cut into silence
        return norm(stereo(y, 0, 0.5), 0.8)
    if kind == "click":
        d = dur or 0.05; n = int(d * SR)
        y = np.sin(2 * np.pi * 2300 * pitch * np.arange(n) / SR) * env_exp(n, 0.004) + hp(noise(n, rng), 3000) * env_exp(n, 0.0025) * 0.5
        return norm(stereo(y), 0.6)
    if kind == "tick":
        d = dur or 0.03; n = int(d * SR)
        y = bp(noise(n, rng), 3500 * pitch, 6500 * pitch) * env_exp(n, 0.004)
        return norm(stereo(y), 0.5)
    if kind == "pop":
        d = dur or 0.09; n = int(d * SR); t = np.arange(n) / SR
        f = 380 * pitch + 650 * pitch * (1 - np.exp(-t / 0.02))
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.03) * np.clip(t / 0.002, 0, 1)
        return norm(stereo(y), 0.6)
    if kind == "snip":  # scissor cut: two metallic transients ~28 ms apart + tiny ring
        d = dur or 0.25; n = int(d * SR); y = np.zeros(n)
        for k, off in enumerate((0.0, 0.028)):
            i = int(off * SR); m = n - i
            tr = bp(noise(m, rng), 2500 * pitch, 9000 * pitch, 2) * env_exp(m, 0.006 + 0.004 * k)
            ring = np.sin(2 * np.pi * (5200 + 800 * k) * pitch * np.arange(m) / SR) * env_exp(m, 0.035) * 0.25
            y[i:] += (tr + ring) * (0.8 if k == 0 else 1.0)
        return norm(stereo(y, 0, 0.2), 0.75)
    if kind == "shimmer":
        d = dur or 1.4; n = int(d * SR); t = np.arange(n) / SR
        y = sum(np.sin(2 * np.pi * f * pitch * t + p) * (1 + 0.4 * np.sin(2 * np.pi * 7 * t + p)) for f, p in ((1760, 0), (2637, 1), (3520, 2), (5274, 3)))
        y = y * env_exp(n, 0.45) * np.clip(t / 0.03, 0, 1) * 0.25
        return norm(stereo(y, 0, 0.7), 0.45)
    if kind == "glitch":
        d = dur or 0.18; n = int(d * SR); y = np.zeros(n)
        for i in range(0, n, int(0.012 * SR)):
            m = min(int(0.008 * SR), n - i)
            y[i:i + m] = np.sign(np.sin(2 * np.pi * rng.uniform(200, 1800) * np.arange(m) / SR)) * rng.uniform(0.2, 0.8)
        return norm(stereo(lp(y, 6000)), 0.45)
    if kind == "rewind":
        d = dur or 0.6; n = int(d * SR); t = np.arange(n) / SR
        y = sweep_filter(noise(n, rng), 6000, 400, "band", q=3) * np.sin(np.pi * t / d)
        return norm(stereo(y, 0, 0.4), 0.6)
    raise ValueError(kind)


# ------------------------------- MUSIC -----------------------------------------------
CHORD = {"min": [0, 3, 7], "maj": [0, 4, 7], "sus2": [0, 2, 7], "min7": [0, 3, 7, 10], "maj7": [0, 4, 7, 11], "add9": [0, 4, 7, 14]}


def midi_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def kick(rng):
    n = int(0.42 * SR); t = np.arange(n) / SR
    f = 46 + 120 * np.exp(-t / 0.03)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.22) + hp(noise(n, rng), 2500) * env_exp(n, 0.004) * 0.35
    return np.tanh(y * 1.5) * 0.9


def clap(rng):
    n = int(0.3 * SR); y = np.zeros(n)
    for off in (0, 0.009, 0.018):
        i = int(off * SR); y[i:] += bp(noise(n - i, rng), 900, 4000) * env_exp(n - i, 0.012 if off < 0.018 else 0.09)
    return y * 0.5


def hat(rng, open_=False):
    n = int((0.22 if open_ else 0.045) * SR)
    return hp(noise(n, rng), 7000) * env_exp(n, 0.07 if open_ else 0.012) * 0.28


def snare(rng):
    n = int(0.32 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (185 + 60 * np.exp(-t / 0.02)) * t) * env_exp(n, 0.07)
    wires = bp(noise(n, rng), 1800, 9000) * env_exp(n, 0.11)
    return np.tanh((body * 0.7 + wires * 0.9) * 1.4) * 0.55


def pluck(f, n, bright=0.6):
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * h * t) * (bright ** (h - 1)) / h for h in range(1, 7))
    return x * env_exp(n, 0.22) * np.clip(t / 0.003, 0, 1)


def lead_voice(f, n, en):
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.12) / 0.2, 0, 1)
    ph = np.cumsum(f * vib) / SR
    x = (2 * (ph % 1) - 1) * 0.5 + np.sign(np.sin(2 * np.pi * ph * 1.003)) * 0.25 + np.sin(2 * np.pi * ph) * 0.6
    x = sweep_filter(x, 900 + 2600 * en, 1400 + 900 * en, "low")
    return x * adsr(n, 0.008, 0.12, 0.65, 0.08)


def stereo_delay(x, spb, fb=0.38, mix=0.28):
    d = int(spb * 0.75 * SR); out = x.copy()
    tap = x.copy()
    for k in range(1, 5):
        tap = np.roll(tap, d, axis=0); tap[:d] = 0; tap = lp(tap, 4500) * fb if tap.ndim == 1 else np.stack([lp(tap[:, c], 4500) for c in range(2)], axis=1) * fb
        side = np.array([1.0, 0.35]) if k % 2 else np.array([0.35, 1.0])
        out = out + tap * side[None, :] * mix / fb
    return out


def motif(rng, length=8):
    # a 2-bar 8th-note motif: chord-tone indices (None = rest); contour = rise, answer, fall
    base = [0, None, 2, 1, None, 2, 3, None]
    return [b if (b is None or rng.random() > 0.15) else (b + 1) % 4 for b in base][:length]


def saw(f, n, detune=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f * (1 + detune)) % 1) - 1


def music(tl):
    meta, mus = tl["meta"], tl.get("music", {})
    dur = meta["duration"] + mus.get("tail", 0.6)
    bpm, off = meta.get("bpm", 120), meta.get("offset", 0.0)
    spb = 60 / bpm
    root = meta.get("key_root", 57)
    rng = np.random.default_rng(meta.get("seed", 5))
    n = int(dur * SR)
    bus = {k: np.zeros((n, 2)) for k in ("drums", "bass", "pad", "arp", "lead")}
    chords = mus.get("chords", [[0, "min"], [-4, "maj"], [-2, "maj"], [-5, "sus2"]])
    sections = mus.get("sections", [{"t0": 0, "t1": dur, "layers": ["kick", "hat", "bass", "pad"], "energy": 0.7}])
    K, C, H, OH, SN = kick(rng), clap(rng), hat(rng), hat(rng, True), snare(rng)
    swing = mus.get("swing", 0.54)  # 8th-note swing (0.5 = straight)
    MOT = motif(np.random.default_rng(meta.get("seed", 5) + 7))
    kick_times = []

    def put(b, x, t, gain=1.0, pan=0.0):
        i = int(round(t * SR))
        if i >= n or i + len(x) <= 0:
            return
        x2 = stereo(x, pan) if x.ndim == 1 else x
        j = min(n, i + len(x2)); s = max(0, -i)
        bus[b][max(0, i):j] += x2[s:j - i] * gain

    total_beats = int(np.ceil((dur - off) / spb)) + 1
    for bi in range(total_beats):
        t = off + bi * spb
        if t < 0 or t >= dur:
            continue
        sec = next((s for s in sections if s["t0"] <= t < s["t1"]), None)
        if not sec:
            continue
        L, en = sec.get("layers", []), sec.get("energy", 0.7)
        beat_in_bar = bi % 4
        if "kick" in L:
            put("drums", K, t, 0.95); kick_times.append(t)
        if "halfkick" in L and beat_in_bar in (0, 2):
            put("drums", K, t, 0.9); kick_times.append(t)
        if "clap" in L and beat_in_bar in (1, 3):
            put("drums", C, t, 0.55 * (0.7 + 0.3 * en), 0.05)
        if "snare" in L and beat_in_bar in (1, 3):
            put("drums", SN, t, 0.6 * (0.75 + 0.25 * en), 0.03)
            if beat_in_bar == 3 and en > 0.7:
                put("drums", SN, t + spb * 0.75, 0.16, -0.1)  # ghost note
        if "hat" in L:
            put("drums", H, t + spb * swing, 0.5 * en * (0.85 + 0.3 * rng.random()), 0.25)
            if "hat16" in L:
                put("drums", H, t, 0.22 * en, -0.25)
            if en > 0.75:
                put("drums", H, t + spb * 0.75, 0.25 * en, -0.2)
        if "ohat" in L:
            put("drums", OH, t + spb / 2, 0.35 * en, -0.25)
        bar = bi // 4
        ch_root, quality = chords[bar % len(chords)]
        notes = [root + ch_root + iv for iv in CHORD[quality]]
        if "bass" in L:
            for k, sub in enumerate((0, 0.5)) if en > 0.6 else enumerate((0,)):
                nn = int(spb * (0.48 if en > 0.6 else 0.9) * SR)
                f = midi_hz(notes[0] - 24)
                x = (saw(f, nn) * 0.6 + np.sin(2 * np.pi * f * np.arange(nn) / SR) * 0.8)
                x = sweep_filter(x, 300 + 1400 * en, 140, "low") * adsr(nn, 0.004, 0.12, 0.6, 0.05)
                put("bass", x, t + sub * spb, 0.5)
        if "sub" in L and beat_in_bar == 0:
            nn = int(spb * 3.9 * SR); f = midi_hz(notes[0] - 24)
            put("bass", np.sin(2 * np.pi * f * np.arange(nn) / SR) * adsr(nn, 0.02, 0.2, 0.8, 0.3), t, 0.45)
        if "pad" in L and beat_in_bar == 0:
            nn = int(spb * 4.2 * SR)
            x = np.zeros(nn)
            for m in notes:
                for dt in (-0.004, 0.0, 0.005):
                    x += saw(midi_hz(m), nn, dt)
            x = lp(x, 700 + 1600 * en) * adsr(nn, 0.35, 0.4, 0.75, 0.6) / (len(notes) * 3)
            put("pad", np.stack([x, np.roll(x, int(0.013 * SR))], axis=1) * 0.55, t)
        if "arp" in L:
            for k in range(2):
                m = notes[(bi * 2 + k) % len(notes)] + 12
                nn = int(spb * 0.45 * SR)
                x = (np.sin(2 * np.pi * midi_hz(m) * np.arange(nn) / SR) + 0.3 * np.sin(2 * np.pi * 2 * midi_hz(m) * np.arange(nn) / SR)) * env_exp(nn, 0.09)
                put("arp", x, t + k * spb / 2, 0.16 * en, 0.35 if k else -0.35)
        if "lead" in L and beat_in_bar == 0 and bar % 2 == 0:
            # authorial motif over 2 bars (8 eighths, swung), varied every 4 bars, chord-tone aware
            for k8, idx in enumerate(MOT):
                if idx is None:
                    continue
                b2 = bar + (k8 // 4)
                cr, cq = chords[b2 % len(chords)]
                tones = [root + cr + iv for iv in CHORD[cq]] + [root + cr + CHORD[cq][0] + 12]
                m = tones[idx % len(tones)] + 12 + (2 if (bar // 4) % 2 and k8 == 6 else 0)
                tt = t + k8 * spb + (k8 % 2) * spb * (swing - 0.5)  # one note per beat over 2 bars, off-beats pushed by the swing
                nn = int(spb * (1.6 if k8 in (3, 7) else 0.7) * SR)
                put("lead", lead_voice(midi_hz(m), nn, en), tt, 0.2 * (0.6 + 0.4 * en), 0.12 if k8 % 2 else -0.12)
        if "pluck" in L:
            for k in range(2):
                m = notes[(bi + k * 2) % len(notes)] + 24
                put("arp", pluck(midi_hz(m), int(spb * 0.6 * SR)), t + (spb * swing if k else 0.0), 0.12 * en, 0.4 if k else -0.4)
    # resolution: the last section can end on a sustained tonic chord with a long tail (never a hard stop)
    if mus.get("ending") == "resolve":
        tr = mus.get("resolve_at", meta["duration"] - 1.6)
        nn = int((dur - tr) * SR); rg = 10 ** (mus.get("resolve_db", 0) / 20)  # resolve_db: keep the chord under the climax
        if nn > 0:
            x = np.zeros(nn)
            for m in [root + iv for iv in (0, 7, 12, 16, 19)]:
                for dt in (-0.004, 0.0, 0.005):
                    x += saw(midi_hz(m), nn, dt)
            x = lp(x, 1500) * adsr(nn, 0.05, 0.6, 0.55, nn / SR * 0.7) / 15
            put("pad", np.stack([x, np.roll(x, int(0.017 * SR))], axis=1) * 0.9 * rg, tr)
            put("bass", np.sin(2 * np.pi * midi_hz(root - 24) * np.arange(nn) / SR) * adsr(nn, 0.02, 0.3, 0.7, nn / SR * 0.7) * 0.5 * rg, tr)
    bus["lead"] = stereo_delay(bus["lead"], spb)
    # sidechain (pump) on bass/pad from kicks
    sc = np.ones(n)
    for kt in kick_times:
        i = int(kt * SR); m = min(n - i, int(0.3 * SR))
        if m > 0:
            sc[i:i + m] = np.minimum(sc[i:i + m], 1 - 0.55 * env_exp(m, 0.09)[::1])
    for b in ("bass", "pad", "arp", "lead"):
        bus[b] *= (1 - (1 - sc) * (0.5 if b == "lead" else 1))[:, None]
    ir = reverb_ir(1.8)
    wet = np.stack([signal.fftconvolve(bus["pad"][:, c] + bus["arp"][:, c] * 0.8 + bus["lead"][:, c] * 0.5 + bus["drums"][:, c] * 0.08, ir[:, c])[:n] for c in range(2)], axis=1)
    mix = bus["drums"] * 0.9 + bus["bass"] * 0.85 + bus["pad"] * 0.8 + bus["arp"] * 0.8 + bus["lead"] * 0.75 + wet * 0.35
    return mix


def apply_gain_ranges(x, ranges, ramp=0.06, release=0.3):
    g = np.ones(len(x))
    for t0, t1, db in ranges:
        a, b = min(len(x), int(t0 * SR)), min(len(x), int(t1 * SR))  # ranges past the buffer end are clamped
        lin = 10 ** (db / 20)
        ra, rr = int(ramp * SR), int(release * SR)
        seg = np.ones(len(x)) * 1.0
        seg[a:b] = lin
        if ra:
            s0 = max(0, a - ra); seg[s0:a] = np.linspace(1, lin, a - s0)
        if rr:
            e1 = min(len(x), b + rr); seg[b:e1] = np.linspace(lin, 1, e1 - b)
        g = np.minimum(g, seg)
    return x * g[:, None]


def place_sfx(n, cues, seed=21):
    out = np.zeros((n, 2))
    for i, c in enumerate(cues):
        x = sfx(c["type"], c.get("dur"), c.get("pitch", 1.0), seed + i)
        if c.get("pan"):
            x = x * np.array([1 - max(0, c["pan"]), 1 + min(0, c["pan"])])[None, :]
        # align the ATTACK (first 2 ms-envelope crossing of 50 % of peak) to the event time: aligning the argmax
        # misplaces multi-transient sounds (a snip's second blade click is its peak, 28 ms after its attack)
        a = np.abs(x).sum(axis=1); w = max(1, int(0.002 * SR)); e = np.convolve(a, np.ones(w) / w, "same")
        lead = int(np.argmax(e >= 0.5 * e.max())) if c.get("align", "attack") in ("attack", "peak") else 0
        if c["type"] in ("riser",):
            lead = len(x)  # risers END on the event
        i0 = int(round(c["t"] * SR)) - lead
        s = max(0, -i0); j = min(n, i0 + len(x))
        if j > max(0, i0):
            out[max(0, i0):j] += x[s:j - i0] * 10 ** (c.get("gain_db", -10) / 20)
    return out


def limiter(x, ceiling=0.89, look=0.003, rel=0.08):
    a = np.abs(x).max(axis=1)
    la = int(look * SR)
    env = np.zeros_like(a); g = 1.0
    req = np.minimum(1.0, ceiling / np.maximum(a, 1e-9))
    req = np.minimum.reduce([np.roll(req, -k) for k in range(0, la, max(1, la // 8))])
    coef = np.exp(-1 / (rel * SR))
    for i in range(len(a)):
        g = req[i] if req[i] < g else req[i] + (g - req[i]) * coef
        env[i] = g
    return x * env[:, None]


def measure(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    txt = r.stderr[r.stderr.rfind("Summary"):]
    i = float(txt.split("I:")[1].split()[0]); tp = float(txt.split("Peak:")[1].split()[0])
    return i, tp


def true_peak_limit(x, ceiling_db=-2.0):  # -2.0 leaves headroom for AAC overshoot (~0.5-0.8 dB)
    """limiter driven by a 4x-oversampled peak estimate (inter-sample peaks), so the AAC encode stays under -1 dBTP"""
    over = np.abs(signal.resample_poly(x, 4, 1, axis=0)).max(axis=1).reshape(-1, 4).max(axis=1)[:len(x)]
    ceil = 10 ** (ceiling_db / 20)
    req = np.minimum(1.0, ceil / np.maximum(over, 1e-9))
    la = int(0.003 * SR)
    req = np.minimum.reduce([np.roll(req, -k) for k in range(0, la, max(1, la // 8))])
    env = np.empty_like(req); g = 1.0; coef = np.exp(-1 / (0.06 * SR))
    for i in range(len(req)):
        g = req[i] if req[i] < g else req[i] + (g - req[i]) * coef
        env[i] = g
    return x * env[:, None]


def loudnorm(x, out, target=-14.0):
    """deterministic loudness: measure (EBU R128) -> gain -> true-peak limit, iterate; no dynamic loudnorm pumping"""
    tmp = out + ".lm.wav"
    for _ in range(4):
        write_wav(tmp, x)
        i, tp = measure(tmp)
        if abs(i - target) <= 0.3 and tp <= -1.8:
            break
        x = true_peak_limit(x * 10 ** ((target - i) / 20))
    os.replace(tmp, out)
    # codec-aware true peak: the delivery is AAC, whose overshoot depends on the material (dense kicks ≈ +1.5 dB).
    ceiling = -2.0
    for _ in range(4):
        aac = out + ".chk.m4a"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out, "-c:a", "aac", "-b:a", "256k", aac], check=True)
        i_aac, tp_aac = measure(aac); os.remove(aac)
        if tp_aac <= -1.1:
            break
        ceiling -= (tp_aac + 1.25)
        import soundfile as sf
        x, _ = sf.read(out, always_2d=True)
        x = true_peak_limit(x * 10 ** ((target - measure(out)[0]) / 20), ceiling)
        write_wav(out, x)
    return measure(out)


def write_wav(path, x):
    import soundfile as sf
    sf.write(path, np.clip(x, -1, 1).astype(np.float32), SR, subtype="PCM_24")


def build(tl_path, out):
    tl = json.load(open(tl_path))
    meta, mus = tl["meta"], tl.get("music", {})
    total = meta["duration"]
    n = int((total) * SR)
    m = music(tl)[:n] if mus.get("enabled", True) else np.zeros((n, 2))
    if len(m) < n:
        m = np.pad(m, ((0, n - len(m)), (0, 0)))
    m = apply_gain_ranges(m, mus.get("gaps", []), ramp=0.03, release=0.01)
    m = apply_gain_ranges(m, mus.get("duck", []), ramp=0.08, release=0.3)
    fo = mus.get("fade_out", 0.0)
    if fo:
        k = int(fo * SR); m[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.5
    fx = place_sfx(n, tl.get("sfx", []))
    vo = np.zeros((n, 2))
    if tl.get("vo"):
        import librosa
        v = tl["vo"]; base = os.path.dirname(os.path.abspath(tl_path))
        y, _ = librosa.load(os.path.join(base, v["file"]), sr=SR, mono=True)
        y = hp(y, 90) * 10 ** (v.get("gain_db", 0) / 20)
        # vo.shifts: [[f0, f1, dt]] in FILE time — move a phrase by dt (> 0 later, < 0 earlier; it must land in a pause
        # >= |dt| on that side), e.g. to put the brand name AFTER a hit, or a word's attack ON a tap. Captions shift too.
        for f0, f1, dt in v.get("shifts", []):
            a, b, d = int(f0 * SR), int(f1 * SR), int(dt * SR)
            seg = y[a:b].copy(); y[max(0, min(a, a + d)):max(b, b + d)] = 0
            a2 = max(0, a + d); y[a2:b + d] += seg[a2 - (a + d):][: len(y[a2:b + d])]
        i0 = int(v.get("t", 0) * SR); j = min(n, i0 + len(y)); vo[i0:j] += np.stack([y[:j - i0]] * 2, axis=1)
        # sidechain duck: music -dB under speech (attack 80 ms, release 300 ms)
        env = np.abs(vo[:, 0]); win = int(0.05 * SR)
        env = np.convolve(env, np.ones(win) / win, mode="same"); on = env > (np.abs(y).max() * 0.04)
        g = np.where(on, 10 ** (-v.get("duck_db", 9) / 20), 1.0).astype(np.float64)
        a_, r_ = np.exp(-1 / (0.08 * SR)), np.exp(-1 / (0.3 * SR)); sm = np.empty_like(g); cur = 1.0
        for k in range(len(g)):
            c = a_ if g[k] < cur else r_
            cur = g[k] + (cur - g[k]) * c; sm[k] = cur
        m = m * sm[:, None]
        # vo.sfx_duck_db: the same sidechain on the SFX bus, so a hit never sits on top of a word
        if v.get("sfx_duck_db"):
            gs = 1 - (1 - sm) * (v["sfx_duck_db"] / max(1e-6, v.get("duck_db", 9)))
            gs = np.clip(gs, 10 ** (-v["sfx_duck_db"] / 20), 1)
            # sync hits are exempt: the hit transient must stay on top (window [t-30 ms, t+150 ms], 20 ms ramps)
            n = len(gs); r = int(0.02 * SR)
            for h in tl.get("qa", {}).get("hits", []):
                t = h if isinstance(h, (int, float)) else h["t"]
                a, b = int((t - 0.03) * SR), int((t + 0.15) * SR)
                ex = np.zeros(n); ex[max(0, a):min(n, b)] = 1
                ex = np.convolve(ex, np.ones(r) / r, "same")
                gs = gs + (1 - gs) * np.clip(ex, 0, 1)
            fx = fx * gs[:, None]
        # hit carve: a short VO dip around each sync hit so the hit transient, not a consonant, owns the onset
        # (vo.carve_db, default 0 = off; window [t-90 ms, t+40 ms], 15 ms ramps)
        cd = v.get("carve_db", 0)
        if cd:
            # a hit marked "carve": false is one where the word itself is the transient (word placed on the tap)
            hits = [h if isinstance(h, (int, float)) else h["t"] for h in tl.get("qa", {}).get("hits", [])
                    if isinstance(h, (int, float)) or h.get("carve", True)]
            vo = apply_gain_ranges(vo, [[t - 0.09, t + 0.04, -abs(cd)] for t in hits], ramp=0.015, release=0.015)
    mg = 10 ** (mus.get("gain_db", -6) / 20); vg = 10 ** (tl.get("vo", {}).get("mix_db", -1) / 20)
    mix = m * mg + fx + vo * vg
    k = 0.95 / (np.abs(mix).max() + 1e-9)
    mix = limiter(mix * k)
    stems = os.path.splitext(out)[0]
    # stems at the mix's own scale (pre-limiter), so speech-vs-music level can be measured
    write_wav(stems + "_music.wav", m * mg * k); write_wav(stems + "_sfx.wav", fx * k)
    if tl.get("vo"):
        write_wav(stems + "_vo.wav", vo * vg * k)
        sp = np.abs(vo[:, 0]) > np.abs(vo[:, 0]).max() * 0.02
        if sp.any():
            r = lambda a: 10 * np.log10((a[sp] ** 2).mean() + 1e-12)
            print(f"speech-over-music (RMS, speech regions): {r(vo[:, 0] * vg) - r((m * mg)[:, 0]):+.1f} dB")
    i, tp = loudnorm(mix, out, meta.get("lufs", -14.0))
    print(f"audio -> {out}  {i:.1f} LUFS  {tp:.1f} dBTP")


def sfx_library(d):
    os.makedirs(d, exist_ok=True)
    for k in ("whoosh", "swish", "impact", "thud", "subdrop", "riser", "click", "tick", "pop", "snip", "shimmer", "glitch", "rewind"):
        write_wav(os.path.join(d, f"{k}.wav"), sfx(k))
    print("sfx library ->", d)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--sfx-library":
        sfx_library(sys.argv[2])
    elif len(sys.argv) >= 3:
        build(sys.argv[1], sys.argv[2])
    else:
        print(__doc__)
