#!/usr/bin/env python3
"""Build a peaceful 10-minute guided pranayama MP3 with soft background music."""
import os
import hashlib
import numpy as np
from gtts import gTTS
from pydub import AudioSegment

SR = 44100
CACHE = "/tmp/pranayama_voice"
os.makedirs(CACHE, exist_ok=True)
OUT = "/home/megha22/workspace/yoga/pranayama_10min.mp3"

# ---------------------------------------------------------------------------
# Voice synthesis (cached, calm Indian-English voice)
# ---------------------------------------------------------------------------
def voice(text, slow=False):
    key = hashlib.md5((text + str(slow)).encode()).hexdigest()
    path = os.path.join(CACHE, key + ".mp3")
    if not os.path.exists(path):
        gTTS(text=text, lang="en", tld="co.in", slow=slow).save(path)
    seg = AudioSegment.from_file(path).set_frame_rate(SR).set_channels(2)
    return seg

# ---------------------------------------------------------------------------
# Timeline builder
# ---------------------------------------------------------------------------
timeline = AudioSegment.silent(duration=0, frame_rate=SR).set_channels(2)

def say(text, gap=0.6, slow=False):
    global timeline
    timeline += voice(text, slow=slow)
    if gap:
        timeline += AudioSegment.silent(duration=int(gap * 1000), frame_rate=SR).set_channels(2)

def pause(seconds):
    global timeline
    timeline += AudioSegment.silent(duration=int(seconds * 1000), frame_rate=SR).set_channels(2)

# ===========================================================================
# 1. WELCOME & SETTLING
# ===========================================================================
say("Welcome to your ten minute pranayama practice.", gap=1.0)
say("Find a comfortable, upright seat. Rest your hands gently on your knees.", gap=1.0)
say("Gently close your eyes, and let your shoulders soften away from your ears.", gap=1.2)
say("Take a slow, natural breath in through the nose.", gap=0.5)
pause(3)
say("And a long, soft breath out.", gap=0.5)
pause(4)
say("Let your breathing settle into its own easy rhythm.", gap=1.0)
pause(6)

# ===========================================================================
# 2. NADI SHODHANA  (alternate nostril, 4-4-6 timing)
# ===========================================================================
say("We begin with Nadi Shodhana, alternate nostril breathing, to balance the mind.", gap=0.8)
say("Raise your right hand. Fold the index and middle fingers toward the palm.", gap=0.8)
say("Use the thumb to close the right nostril, and the ring finger to close the left.", gap=1.0)
say("We will inhale for four counts, hold for four, and exhale for six.", gap=1.0)

# Round 1
say("Close the right nostril. Inhale gently through the left.", gap=0.3)
say("Two, three, four.", gap=0.3)
pause(0.5)
say("Close both nostrils, and hold. Two, three, four.", gap=0.3)
pause(0.5)
say("Open the right nostril, and exhale slowly. Two, three, four, five, six.", gap=0.6)
pause(1)
say("Inhale through the right. Two, three, four.", gap=0.3)
say("Hold. Two, three, four.", gap=0.3)
pause(0.5)
say("Open the left, and exhale. Two, three, four, five, six.", gap=0.8)
pause(1.5)

# Round 2
say("Continue on your own. Inhale left.", gap=0.3)
pause(3.5)
say("Hold.", gap=0.3)
pause(3.5)
say("Exhale right.", gap=0.3)
pause(5)
say("Inhale right.", gap=0.3)
pause(3.5)
say("Hold.", gap=0.3)
pause(3.5)
say("Exhale left.", gap=0.3)
pause(5)

# Round 3 (silent guidance)
say("Continue for two more rounds, in silence. Follow your own steady rhythm.", gap=0.8)
pause(34)
say("Keep the breath smooth and unhurried.", gap=0.8)
pause(28)
say("Release the hand. Let the breath flow freely through both nostrils.", gap=1.0)
pause(6)

# ===========================================================================
# 3. UJJAYI  (ocean breath)
# ===========================================================================
say("Now, Ujjayi breath, the ocean sounding breath.", gap=0.8)
say("Gently constrict the back of your throat, as if fogging a mirror, but with the mouth closed.", gap=1.0)
say("Breathe in through the nose, creating a soft, oceanic whisper.", gap=0.3)
pause(4)
say("And breathe out, with the same gentle sound.", gap=0.3)
pause(5)
say("Inhale, long and smooth.", gap=0.3)
pause(4)
say("Exhale, slow and complete.", gap=0.3)
pause(5)
say("Continue at your own pace. Let each breath sound like a calm sea.", gap=0.8)
pause(38)
say("Inhale, drawing in calm.", gap=0.3)
pause(4)
say("Exhale, releasing tension.", gap=0.3)
pause(6)
say("Soften the throat, and let the breath return to normal.", gap=1.0)
pause(5)

# ===========================================================================
# 4. BRAHMARI  (humming bee breath)
# ===========================================================================
say("Next, Brahmari, the humming bee breath, to calm the nervous system.", gap=0.8)
say("If comfortable, rest your thumbs gently on the cartilage of your ears.", gap=0.8)
say("Take a full breath in through the nose.", gap=0.3)
pause(3)
say("And as you exhale, make a smooth, steady humming sound.", gap=0.3)
say("Mmmmmmmmmm.", gap=0.4)
pause(5)
say("Inhale again, slowly.", gap=0.3)
pause(3)
say("And hum your exhale, feeling the gentle vibration in your head.", gap=0.3)
pause(6)
say("Two more rounds on your own. Inhale.", gap=0.3)
pause(4)
say("And hum.", gap=0.3)
pause(9)
say("Inhale.", gap=0.3)
pause(4)
say("And hum.", gap=0.3)
pause(9)
say("Lower your hands, and rest in the silence that follows.", gap=1.0)
pause(8)

# ===========================================================================
# 5. KAPALBHATI  (skull-shining breath)
# ===========================================================================
say("Finally, Kapalbhati, the skull shining breath, an energising practice.", gap=0.8)
say("Sit tall. The inhale is passive; the exhale is a short, sharp pull of the belly.", gap=1.0)
say("Take a relaxed breath in, and we begin a round of rapid exhalations.", gap=0.6)
say("Pump, pump, pump, pump, pump, pump, pump, pump.", gap=0.2)
say("Keep going, at your own steady pace.", gap=0.2)
pause(8)
say("And stop. Inhale deeply.", gap=0.4)
pause(2)
say("Exhale, and relax. Let the breath be completely natural.", gap=1.0)
pause(5)
say("One more round. Begin pumping the breath.", gap=0.4)
pause(16)
say("And stop. Inhale fully.", gap=0.4)
pause(2)
say("Exhale, and let everything go.", gap=1.0)
pause(8)

# ===========================================================================
# 6. CLOSING
# ===========================================================================
say("Allow your breath to return to its natural, effortless flow.", gap=1.0)
pause(10)
say("Notice the calm and clarity within you. The stillness of the mind.", gap=1.2)
pause(12)
say("When you are ready, gently deepen your breath.", gap=0.8)
say("Begin to bring soft movement back to your fingers and toes.", gap=1.0)
say("And whenever you feel ready, slowly open your eyes.", gap=1.0)
say("Thank you for practicing. Carry this peace with you.", gap=0.5)
pause(8)

# ---------------------------------------------------------------------------
# Background ambient pad (soft sine chord + gentle airy noise)
# ---------------------------------------------------------------------------
def ambient(total_ms):
    n = int(SR * total_ms / 1000)
    t = np.arange(n) / SR
    # Calm A-minor-ish drone
    freqs = [110.0, 164.81, 220.0, 329.63]
    pad = np.zeros(n)
    for i, f in enumerate(freqs):
        detune = 1.0 + 0.0008 * np.sin(2 * np.pi * 0.05 * t + i)
        lfo = 0.55 + 0.45 * np.sin(2 * np.pi * (0.03 + 0.01 * i) * t)
        pad += lfo * np.sin(2 * np.pi * f * detune * t) / (i + 1.6)
    # Soft airy noise, low-passed
    noise = np.random.normal(0, 1, n)
    k = 600
    kernel = np.ones(k) / k
    noise = np.convolve(noise, kernel, mode="same")
    noise *= 0.25 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.02 * t))
    mix = 0.6 * pad + 0.4 * noise
    mix /= np.max(np.abs(mix)) + 1e-9
    # Gentle fade in/out
    fade = int(SR * 4)
    env = np.ones(n)
    env[:fade] = np.linspace(0, 1, fade)
    env[-fade:] = np.linspace(1, 0, fade)
    mix *= env
    stereo = np.stack([mix, np.roll(mix, 1200)], axis=1)  # subtle width
    audio = np.int16(stereo * 0.9 * 32767)
    return AudioSegment(audio.tobytes(), frame_rate=SR, sample_width=2, channels=2)

# ---------------------------------------------------------------------------
# Mix & export
# ---------------------------------------------------------------------------
total_ms = len(timeline)
print(f"Voice timeline: {total_ms/1000:.1f} s")

music = ambient(total_ms) - 18  # keep music soft, voice dominant
voice_track = timeline + 2      # slight lift on voice
final = music.overlay(voice_track)
final = final.normalize(headroom=2.0)

final.export(OUT, format="mp3", bitrate="192k")
print(f"Exported: {OUT}  ({len(final)/1000:.1f} s)")
