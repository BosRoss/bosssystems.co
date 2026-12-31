"""read_video.py FILE OUTDIR   For a video the user sends: stills every few seconds, plus the speech as text. Runs on this machine only."""
import subprocess, sys
from pathlib import Path
f, o = Path(sys.argv[1]), Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True)
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf", f"fps=1/{max(1, d / 36):.3f},scale=540:-2", str(o / "f%02d.jpg")], check=True)
has = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip()
if not has: print("no sound in this file"); sys.exit()
import numpy as np
from faster_whisper import WhisperModel
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
seg, _ = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4).transcribe(np.frombuffer(raw, np.float32), vad_filter=True)
t = "\n".join(f"{s.start:6.1f}  {s.text.strip()}" for s in seg); (o / "speech.txt").write_text(t); print(t or "no speech found")
