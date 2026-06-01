#!/usr/bin/env python3
"""Generate a 30-minute Vata-grounding pose-card video:
   calming cards per pose + live countdown timer + progress bar + ambient music
   + soft spoken pose announcements.
Outputs: vata_grounding_30min.mp4
"""
import os, subprocess, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS
from pydub import AudioSegment

W, H, FPS = 1280, 720, 30
SR = 44100
WORK = "/tmp/vata_video"
CARDS = os.path.join(WORK, "cards")
CLIPS = os.path.join(WORK, "clips")
VOICE = os.path.join(WORK, "voice")
for d in (WORK, CARDS, CLIPS, VOICE):
    os.makedirs(d, exist_ok=True)
OUT = "/home/megha22/workspace/yoga/vata_grounding_30min.mp4"

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_L = "/usr/share/fonts/truetype/dejavu/DejaVuSans-ExtraLight.ttf"

# ---------------------------------------------------------------------------
# Routine: (section, pose name, instruction, breath_hint, seconds, announce)
# ---------------------------------------------------------------------------
SEG = [
    ("Welcome", "Vata Grounding", "30-minute slow, grounding full-body stretch", "Settle in", 15,
     "Welcome to your thirty minute vata grounding practice. Find a comfortable seat."),
    # 1. Centering
    ("1 · Centering", "Grounding Breath", "Sit tall. Inhale 4, exhale 6. Feel heavy and warm.", "10 slow breaths", 180,
     "Begin with centering. Sit tall, and breathe. Inhale for four, exhale for six."),
    # 2. Warm-up
    ("2 · Warm-Up", "Seated Cat–Cow", "Round and arch the spine with the breath.", "6 rounds", 60,
     "Seated cat and cow. Move the spine gently with your breath."),
    ("2 · Warm-Up", "Seated Side Stretch", "Reach up and over; lengthen each side.", "4 breaths / side", 60,
     "Seated side stretch. Reach up and over to one side, then the other."),
    ("2 · Warm-Up", "Seated Twist", "Exhale to deepen the gentle spinal twist.", "4 breaths / side", 60,
     "Seated twist. Exhale and gently turn the spine, both sides."),
    ("2 · Warm-Up", "Neck & Shoulder Rolls", "Slow circles to release tension.", "3 each direction", 60,
     "Slow neck and shoulder rolls. Release any holding."),
    # 3. Table-top
    ("3 · Table-Top", "Cat–Cow", "On hands and knees, flow spine with breath.", "8 rounds", 100,
     "Come to hands and knees. Cat and cow, flowing with the breath."),
    ("3 · Table-Top", "Thread the Needle", "Thread one arm under; rest the shoulder.", "5 breaths / side", 80,
     "Thread the needle. Slide one arm under, and rest the shoulder down. Then switch."),
    # 4. Standing
    ("4 · Standing", "Mountain · Tadasana", "Feet rooted, four corners pressing down.", "5 breaths", 60,
     "Rise to mountain pose. Root the feet, stand tall and steady."),
    ("4 · Standing", "Standing Forward Fold", "Soft knees, let the head hang heavy.", "6 breaths", 70,
     "Fold forward. Soften the knees, let the head hang heavy."),
    ("4 · Standing", "Low Lunge", "Sink the hips; lengthen the back leg.", "5 breaths / side", 90,
     "Step back to a low lunge. Sink the hips. Hold each side."),
    ("4 · Standing", "Warrior II", "Strong, rooted legs; soft steady gaze.", "5 breaths / side", 100,
     "Warrior two. Strong rooted legs, arms wide, steady gaze. Both sides."),
    ("4 · Standing", "Tree · Vrksasana", "Steady gaze; grow tall and balanced.", "5 breaths / side", 100,
     "Tree pose. Find a steady gaze, and grow tall. Balance on each side."),
    # 5. Floor
    ("5 · Floor", "Down Dog → Child's Pose", "Flow 3 times; then rest and breathe.", "5 breaths rest", 90,
     "Downward dog, flowing to child's pose. Then rest, and breathe."),
    ("5 · Floor", "Sphinx", "Gentle warming backbend; soft shoulders.", "5 breaths", 70,
     "Lie down for sphinx pose. A gentle, warming backbend."),
    ("5 · Floor", "Seated Forward Fold", "Long exhales; fold from the hips.", "6 breaths", 90,
     "Seated forward fold. Fold from the hips with long exhales."),
    ("5 · Floor", "Reclined Butterfly", "Soles together, fully supported and open.", "8 breaths", 110,
     "Reclined butterfly. Soles of the feet together, and completely relax."),
    ("5 · Floor", "Reclined Twist", "Knees to one side; release the spine.", "5 breaths / side", 120,
     "Reclined twist. Drop the knees to one side, then the other."),
    # 6. Rest
    ("6 · Rest", "Savasana", "Stay warm. Let the body be heavy and calm.", "Total rest", 255,
     "Settle into savasana. Stay warm, let the body be heavy, and simply rest."),
    ("6 · Rest", "Gentle Exit", "Deepen the breath; roll to your side; sit up.", "Slowly return", 30,
     "Slowly deepen your breath. Roll to your side, and gently rise. Thank you."),
]

ACCENT = (198, 167, 96)      # warm gold
BG_TOP = (32, 38, 46)
BG_BOT = (18, 22, 28)
TEXT = (236, 232, 222)
MUTE = (150, 156, 150)

def font(path, size):
    return ImageFont.truetype(path, size)

def gradient_bg():
    base = Image.new("RGB", (W, H), BG_BOT)
    top = np.array(BG_TOP); bot = np.array(BG_BOT)
    arr = np.zeros((H, W, 3), np.uint8)
    for y in range(H):
        f = y / (H - 1)
        arr[y, :] = (top * (1 - f) + bot * f).astype(np.uint8)
    return Image.fromarray(arr)

def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)

def make_card(i, section, pose, instr, hint):
    img = gradient_bg()
    d = ImageDraw.Draw(img)
    # subtle vignette circle
    d.ellipse([W/2-360, -260, W/2+360, 460], outline=(60, 66, 70), width=2)
    centered(d, 70, section.upper(), font(FONT_R, 30), ACCENT)
    centered(d, 250, pose, font(FONT_B, 72), TEXT)
    centered(d, 360, instr, font(FONT_L, 34), TEXT)
    centered(d, 430, hint, font(FONT_R, 28), MUTE)
    # timer label
    centered(d, 520, "time remaining", font(FONT_R, 22), MUTE)
    path = os.path.join(CARDS, f"card_{i:02d}.png")
    img.save(path)
    return path

def esc(t):
    return t.replace(":", "\\:").replace("'", "\u2019")

def make_clip(i, card, dur):
    """Image + live mm:ss countdown + bottom progress bar."""
    out = os.path.join(CLIPS, f"clip_{i:02d}.mp4")
    timer = (f"drawtext=fontfile={FONT_B}:"
             f"text='%{{eif\\:floor(({dur}-t)/60)\\:d}}\\:%{{eif\\:mod(floor({dur}-t)\\,60)\\:d\\:2}}':"
             f"fontcolor=#ECE8DE:fontsize=120:x=(w-text_w)/2:y=560")
    bar_bg = "drawbox=x=190:y=685:w=900:h=8:color=#3A4046@1.0:t=fill"
    bar_fg = f"drawbox=x=190:y=685:w='900*t/{dur}':h=8:color=#C6A760@1.0:t=fill"
    vf = f"{timer},{bar_bg},{bar_fg},format=yuv420p"
    cmd = ["ffmpeg", "-y", "-loop", "1", "-t", str(dur), "-i", card,
           "-vf", vf, "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
           "-pix_fmt", "yuv420p", out]
    subprocess.run(cmd, check=True, capture_output=True)
    return out

# ---------------------------------------------------------------------------
# Voice announcements -> full-length voice track
# ---------------------------------------------------------------------------
def tts(text):
    key = hashlib.md5(text.encode()).hexdigest()
    p = os.path.join(VOICE, key + ".mp3")
    if not os.path.exists(p):
        gTTS(text=text, lang="en", tld="co.in").save(p)
    return AudioSegment.from_file(p).set_frame_rate(SR).set_channels(2)

def build_voice_track(total_ms):
    track = AudioSegment.silent(duration=total_ms, frame_rate=SR).set_channels(2)
    t = 0
    for (_, _, _, _, secs, announce) in SEG:
        clip = tts(announce) + 2
        track = track.overlay(clip, position=int(t * 1000) + 400)
        t += secs
    return track

# ---------------------------------------------------------------------------
# Ambient music loop (reuse soft sine-chord pad)
# ---------------------------------------------------------------------------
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
    k = 600
    noise = np.convolve(noise, np.ones(k) / k, mode="same")
    noise *= 0.25 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.02 * t))
    mix = 0.6 * pad + 0.4 * noise
    mix /= np.max(np.abs(mix)) + 1e-9
    # crossfade-friendly seamless-ish fade at the very ends
    f = int(SR * 2)
    mix[:f] *= np.linspace(0, 1, f)
    mix[-f:] *= np.linspace(1, 0, f)
    stereo = np.stack([mix, np.roll(mix, 1200)], axis=1)
    audio = np.int16(stereo * 0.9 * 32767)
    seg = AudioSegment(audio.tobytes(), frame_rate=SR, sample_width=2, channels=2)
    p = os.path.join(WORK, "ambient_loop.wav")
    seg.export(p, format="wav")
    return p

# ===========================================================================
def main():
    total = sum(s[4] for s in SEG)
    print(f"Total duration: {total}s ({total/60:.1f} min), {len(SEG)} segments")

    # 1) cards + clips
    listfile = os.path.join(WORK, "concat.txt")
    with open(listfile, "w") as lf:
        for i, (section, pose, instr, hint, secs, _) in enumerate(SEG):
            card = make_card(i, section, pose, instr, hint)
            clip = make_clip(i, card, secs)
            lf.write(f"file '{clip}'\n")
            print(f"  clip {i:02d}: {pose} ({secs}s)")

    video_only = os.path.join(WORK, "video_only.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listfile,
                    "-c", "copy", video_only], check=True, capture_output=True)
    print("Concatenated video track.")

    # 2) audio: voice track + looped ambient
    voice = build_voice_track(total * 1000)
    ambient = AudioSegment.from_file(ambient_loop(120)) - 17
    n_loops = total // 120 + 1
    bed = (ambient * int(n_loops))[: total * 1000]
    full_audio = bed.overlay(voice + 1)
    full_audio = full_audio.normalize(headroom=2.0)
    audio_path = os.path.join(WORK, "full_audio.m4a")
    full_audio.export(audio_path, format="ipod", bitrate="160k")
    print("Built audio track (ambient + voice).")

    # 3) mux
    subprocess.run(["ffmpeg", "-y", "-i", video_only, "-i", audio_path,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", OUT], check=True, capture_output=True)
    print(f"Exported: {OUT}")

if __name__ == "__main__":
    main()
