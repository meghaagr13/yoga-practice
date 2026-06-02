#!/usr/bin/env python3
"""20-minute pranayama: 5 min each of Anulom Vilom, Ujjayi, Kapalbhati,
Brahmari + Aum chanting. Minimal cueing, soft ambient bed, mostly breathing space."""
import os, hashlib
import numpy as np
from gtts import gTTS
from pydub import AudioSegment

SR = 44100
SECT = 300_000  # 5 minutes per section in ms
CACHE = "/tmp/pranayama20_voice"
os.makedirs(CACHE, exist_ok=True)
OUT = "/home/megha22/workspace/yoga/pranayama_20min.mp3"

def voice(text, slow=False):
    key = hashlib.md5((text + str(slow)).encode()).hexdigest()
    p = os.path.join(CACHE, key + ".mp3")
    if not os.path.exists(p):
        gTTS(text=text, lang="en", tld="co.in", slow=slow).save(p)
    return AudioSegment.from_file(p).set_frame_rate(SR).set_channels(2)

def silent(ms):
    return AudioSegment.silent(duration=int(ms), frame_rate=SR).set_channels(2)

class Section:
    """Accumulates cues + pauses, then pads to exactly 5 minutes."""
    def __init__(self):
        self.seg = silent(0)
    def say(self, text, gap=0.6, slow=False):
        self.seg += voice(text, slow=slow)
        if gap:
            self.seg += silent(gap * 1000)
    def pause(self, seconds):
        self.seg += silent(seconds * 1000)
    def finish(self):
        pad = SECT - len(self.seg)
        if pad < 0:
            raise ValueError(f"Section overran by {-pad/1000:.1f}s")
        return self.seg + silent(pad)

# ===========================================================================
# 1. ANULOM VILOM (alternate nostril) — 5 min
# ===========================================================================
s1 = Section()
s1.say("Anulom Vilom. Alternate nostril breathing.", gap=0.8)
s1.say("Close the right nostril. Inhale through the left.", gap=0.4)
s1.pause(3.5)
s1.say("Close the left. Exhale through the right.", gap=0.4)
s1.pause(4)
s1.say("Inhale right.", gap=0.4)
s1.pause(3.5)
s1.say("Exhale left.", gap=0.4)
s1.pause(4)
s1.say("Continue at your own steady pace.", gap=1.0)
# rest of the 5 minutes is silent breathing over music
a1 = s1.finish()

# ===========================================================================
# 2. UJJAYI (ocean breath) — 5 min
# ===========================================================================
s2 = Section()
s2.say("Ujjayi. Ocean breath.", gap=0.8)
s2.say("Gently constrict the throat. Breathe in with a soft ocean sound.", gap=0.4)
s2.pause(4)
s2.say("And breathe out, long and smooth.", gap=0.4)
s2.pause(5)
s2.say("Continue on your own.", gap=1.0)
a2 = s2.finish()

# ===========================================================================
# 3. KAPALBHATI (skull-shining) — 5 min
# ===========================================================================
s3 = Section()
s3.say("Kapalbhati. Skull shining breath.", gap=0.8)
s3.say("Passive inhale, sharp exhale from the belly. Begin.", gap=0.4)
s3.pause(40)
s3.say("Stop. Inhale deeply, and rest.", gap=0.6)
s3.pause(10)
s3.say("Begin the next round.", gap=0.4)
s3.pause(45)
s3.say("Stop. Inhale, and rest.", gap=0.6)
s3.pause(12)
s3.say("One more round. Begin.", gap=0.4)
s3.pause(45)
s3.say("And stop. Inhale fully, and relax.", gap=1.0)
a3 = s3.finish()

# ===========================================================================
# 4. BRAHMARI + AUM CHANTING — 5 min
# ===========================================================================
s4 = Section()
s4.say("Brahmari, the humming bee breath, with Aum chanting.", gap=0.8)
s4.say("Inhale deeply.", gap=0.4)
s4.pause(3)
s4.say("And hum your exhale. Mmmmmmmm.", gap=0.4)
s4.pause(6)
s4.say("Again, inhale.", gap=0.4)
s4.pause(3)
s4.say("And hum.", gap=0.4)
s4.pause(7)
s4.say("Now, chant Aum. Inhale deeply.", gap=0.4)
s4.pause(3)
# Three rounds of Aum chanting
for _ in range(3):
    s4.say("Auuuuum.", gap=0.4, slow=True)
    s4.pause(9)
    s4.say("Inhale.", gap=0.4)
    s4.pause(3)
s4.say("Continue chanting Aum on your own, at your own pace.", gap=1.0)
s4.pause(14)
s4.say("Let the sound fade into silence, and simply rest.", gap=1.0)
a4 = s4.finish()

# ===========================================================================
# Ambient bed (loop a soft sine-chord pad)
# ===========================================================================
def ambient_loop(seconds=120):
    n = int(SR * seconds)
    t = np.arange(n) / SR
    freqs = [110.0, 164.81, 220.0, 329.63]
    pad = np.zeros(n)
    for i, f in enumerate(freqs):
        detune = 1.0 + 0.0008 * np.sin(2 * np.pi * 0.05 * t + i)
        lfo = 0.55 + 0.45 * np.sin(2 * np.pi * (0.03 + 0.01 * i) * t)
        pad += lfo * np.sin(2 * np.pi * f * detune * t) / (i + 1.6)
    noise = np.random.normal(0, 1, n)
    noise = np.convolve(noise, np.ones(600) / 600, mode="same")
    noise *= 0.25 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.02 * t))
    mix = 0.6 * pad + 0.4 * noise
    mix /= np.max(np.abs(mix)) + 1e-9
    f = int(SR * 2)
    mix[:f] *= np.linspace(0, 1, f)
    mix[-f:] *= np.linspace(1, 0, f)
    stereo = np.stack([mix, np.roll(mix, 1200)], axis=1)
    audio = np.int16(stereo * 0.9 * 32767)
    return AudioSegment(audio.tobytes(), frame_rate=SR, sample_width=2, channels=2)

# ===========================================================================
voice_track = a1 + a2 + a3 + a4
total_ms = len(voice_track)
print(f"Voice timeline: {total_ms/1000:.1f} s ({total_ms/60000:.1f} min)")

loop = ambient_loop(120) - 17
n_loops = total_ms // len(loop) + 1
bed = (loop * int(n_loops))[:total_ms]
final = bed.overlay(voice_track + 2).normalize(headroom=2.0)
final.export(OUT, format="mp3", bitrate="192k")
print(f"Exported: {OUT} ({len(final)/1000:.1f} s)")
