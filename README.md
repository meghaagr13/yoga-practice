# 🧘 Yoga Practice

A small personal collection of guided yoga and pranayama practices, including a
self-generated guided breathing audio and a grounding yoga routine.

## Contents

| File | Description |
|------|-------------|
| [`pranayama_10min.mp3`](./pranayama_10min.mp3) | 10-minute guided pranayama audio with soft background music |
| [`build_pranayama.py`](./build_pranayama.py) | Script that generates the pranayama audio (editable) |
| [`vata_grounding_30min_routine.md`](./vata_grounding_30min_routine.md) | 30-minute Vata-grounding full-body stretch routine + video links |

---

## 🎧 10-Minute Guided Pranayama

A peaceful, voice-guided breathing session over a soft ambient soundscape.
The background music stays gentle and low so it fills the silent breathing pauses
without distracting from the guidance.

**Covered techniques (with breath timing cues):**
1. **Welcome & settling** — natural breath
2. **Nadi Shodhana** (alternate nostril) — guided **4-count inhale, 4 hold, 6 exhale**
3. **Ujjayi** (ocean breath) — soft throat constriction, long smooth breaths
4. **Brahmari** (humming bee breath) — calming exhale with humming vibration
5. **Kapalbhati** (skull-shining breath) — energising rapid exhalations
6. **Closing** — return to natural breath and rest

### Regenerate / customise the audio

The voice is produced with [gTTS](https://pypi.org/project/gTTS/) (Indian-English),
and the ambient pad is synthesised with NumPy. Mixing uses `pydub` + `ffmpeg`.

```bash
pip install gTTS pydub numpy
sudo apt-get install -y ffmpeg   # if not already installed
python3 build_pranayama.py       # outputs pranayama_10min.mp3
```

Edit the cue text or `pause(...)` durations in `build_pranayama.py` to change the
wording, pacing, or breath counts (e.g. switch Nadi Shodhana to 4-7-8).

> Tip: for a more natural neural voice you can swap gTTS for
> [`edge-tts`](https://pypi.org/project/edge-tts/) (e.g. voice `en-IN-NeerjaNeural`).

---

## 🌿 30-Minute Vata-Grounding Routine

A slow, warming, full-body stretch sequence to settle Vata energy and feel rooted.
See [`vata_grounding_30min_routine.md`](./vata_grounding_30min_routine.md) for the full
step-by-step practice plus two verified follow-along videos.

---

## Requirements
- Python 3.9+
- `ffmpeg`
- Python packages: `gTTS`, `pydub`, `numpy`

## Disclaimer
These materials are for general wellbeing and are **not medical advice**. Practise
within a comfortable range, and consult a professional if you have health concerns.
