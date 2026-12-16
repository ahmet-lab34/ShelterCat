# Placeholder meow for the Shelter Cat "Sound" tell.
# Replace Assets/Sounds/Meow.wav with a real recording any time (keep the .meta).
# Run: <venv python> make_meow.py
import os, uuid, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "..", "..", "Assets", "Sounds")
OUT = os.path.join(OUT_DIR, "Meow.wav")
SR = 44100
DUR = 0.65

t = np.linspace(0, DUR, int(SR * DUR), endpoint=False)
u = t / DUR  # 0..1 through the meow

# Pitch: rises from 600 Hz to 950 Hz ("mee"), then falls to 480 Hz ("ow"), with a little vibrato.
pitch = np.interp(u, [0.0, 0.3, 1.0], [600.0, 950.0, 480.0])
pitch *= 1.0 + 0.015 * np.sin(2 * np.pi * 6.0 * t)
phase = 2 * np.pi * np.cumsum(pitch) / SR

# Harmonics: bright at the start, darker at the end (ee -> ow).
bright = np.interp(u, [0.0, 0.35, 1.0], [1.0, 0.9, 0.25])
sig = np.zeros_like(t)
for k in range(1, 9):
    weight = (1.0 / k) * (bright ** (k - 1))
    sig += weight * np.sin(k * phase)

# Volume: soft "m" start, full in the middle, fade out.
env = np.interp(u, [0.0, 0.08, 0.2, 0.75, 1.0], [0.0, 0.35, 1.0, 0.7, 0.0])
sig *= env
sig += 0.01 * np.random.default_rng(7).standard_normal(len(t)) * env  # a bit of breath

sig = sig / np.abs(sig).max() * 0.85  # peak 0.85
pcm = (sig * 32767).astype("<i2")

os.makedirs(OUT_DIR, exist_ok=True)
with wave.open(OUT, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())

meta = OUT + ".meta"
if not os.path.exists(meta):  # keep the guid stable when re-run
    with open(meta, "w", encoding="utf-8", newline="\n") as f:
        f.write(
            "fileFormatVersion: 2\n"
            f"guid: {uuid.uuid4().hex}\n"
            "AudioImporter:\n"
            "  externalObjects: {}\n"
            "  serializedVersion: 8\n"
            "  defaultSettings:\n"
            "    serializedVersion: 2\n"
            "    loadType: 0\n"
            "    sampleRateSetting: 0\n"
            "    sampleRateOverride: 44100\n"
            "    compressionFormat: 1\n"
            "    quality: 1\n"
            "    conversionMode: 0\n"
            "    preloadAudioData: 0\n"
            "  platformSettingOverrides: {}\n"
            "  forceToMono: 0\n"
            "  normalize: 1\n"
            "  loadInBackground: 0\n"
            "  ambisonic: 0\n"
            "  3D: 1\n"
            "  userData: \n"
            "  assetBundleName: \n"
            "  assetBundleVariant: \n"
        )
print("meow done:", OUT, f"{DUR}s")
