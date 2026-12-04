"""The picture for the one-page spectrogram introduction given to each expert (expert_review/04_session_script.html, handout).
Synthetic sounds, not a real voice: a high hiss like /s/ and a lower hiss like /ʃ/, each followed by a vowel, drawn the way the Teacher view draws
a spectrogram (time across, frequency up, darker = louder). Run: python make_primer_figure.py  ->  primer_spectrogram.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import spectrogram

SR = 16000
rng = np.random.default_rng(1)


def hiss(lo: float, hi: float, seconds: float) -> np.ndarray:
    n = int(seconds * SR)
    spec = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    spec[(f < lo) | (f > hi)] = 0
    x = np.fft.irfft(spec, n)
    return 0.15 * x / np.abs(x).max()


def vowel(seconds: float) -> np.ndarray:
    t = np.arange(int(seconds * SR)) / SR
    return 0.4 * sum(a * np.sin(2 * np.pi * f * t) for f, a in [(150, 1), (300, .6), (450, .3), (2300, .25), (3000, .15)])


gap = np.zeros(int(0.25 * SR))
x = np.concatenate([gap, hiss(4500, 7500, 0.6), vowel(0.4), gap, hiss(2200, 4500, 0.6), vowel(0.4), gap])
f, t, s = spectrogram(x, SR, nperseg=512, noverlap=384)
db = 10 * np.log10(s + 1e-12)

# Plain print style: serif, black and grey only; the caption is in the handout, not in the picture.
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"], "font.size": 10})
fig, ax = plt.subplots(figsize=(9, 3.4), dpi=200)
ax.pcolormesh(t, f, db, cmap="Greys", vmin=db.max() - 70, vmax=db.max(), shading="auto")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Frequency (Hz)")
ax.set_ylim(0, 8000)
for x0, label in [(0.25, "(a) /s/: high hiss"), (1.5, "(b) /ʃ/: lower hiss")]:
    ax.axvspan(x0, x0 + 0.6, facecolor="none", edgecolor="black", hatch="///", linewidth=0, alpha=.35)
    ax.axvline(x0, color="black", lw=.6, ls="--")
    ax.axvline(x0 + 0.6, color="black", lw=.6, ls="--")
    ax.text(x0 + 0.3, 7750, label, ha="center", va="top", fontsize=10, bbox=dict(boxstyle="square,pad=0.2", fc="white", ec="none"))
for x0 in (0.85, 2.1):
    ax.annotate("vowel", xy=(x0 + 0.2, 450), xytext=(x0 + 0.2, 1700), ha="center", fontsize=9.5,
                arrowprops=dict(arrowstyle="->", lw=.7, color="black"), bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
fig.tight_layout()
fig.savefig(Path(__file__).with_name("primer_spectrogram.png"))
print("ok")
