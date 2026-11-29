import json, subprocess, wave, os
import numpy as np
from script import SCENES, tts_text

SR = 48000
LEAD, GAP, TAIL = 0.7, 0.45, 1.0
os.makedirs("audio", exist_ok=True)

def synth(text, path):
    raw = path + ".raw.wav"
    D = "/home/claude/tts/vits-piper-pt_BR-faber-medium"
    subprocess.run(["python3", "-m", "piper", "-m", f"{D}/pt_BR-faber-medium.onnx", "-c", f"{D}/pt_BR-faber-medium.onnx.json",
                    "--length-scale", "1.0", "--sentence-silence", "0.25", "-f", raw], input=text.encode(), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-ar", str(SR), "-ac", "1",
                    "-af", "highpass=f=70,loudnorm=I=-18:TP=-2", path], check=True)
    with wave.open(path) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)

timing = []
for si, (key, title, sents) in enumerate(SCENES):
    parts = [np.zeros(int(LEAD * SR), np.float32)]
    t = LEAD
    st = []
    for k, s in enumerate(sents):
        a = synth(tts_text(s), f"audio/{si}_{k}.wav")
        d = len(a) / SR
        st.append({"text": s, "start": t, "end": t + d})
        parts.append(a)
        t += d
        g = GAP if k < len(sents) - 1 else TAIL
        parts.append(np.zeros(int(g * SR), np.float32))
        t += g
    audio = np.concatenate(parts)
    dur = len(audio) / SR
    with wave.open(f"audio/scene{si}.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.clip(audio, -32768, 32767).astype(np.int16).tobytes())
    # envelope por frame (30 fps)
    n = int(round(dur * 30))
    hop = SR / 30
    env = [float(np.sqrt(np.mean(audio[int(i*hop):int((i+1)*hop)] ** 2) + 1e-9)) for i in range(n)]
    timing.append({"key": key, "title": title, "dur": n / 30, "frames": n, "sents": st, "env": env})
    print(si, key, round(dur, 1))

json.dump(timing, open("timing.json", "w"))
print("total", round(sum(x["dur"] for x in timing), 1))
