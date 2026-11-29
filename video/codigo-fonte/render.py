import json, math, os, subprocess, sys
import numpy as np
from PIL import Image
from gfx import *
from scenes import SCENE_CLASSES
import avatar

FPS = 30
timing = json.load(open("timing.json"))
TOTAL = sum(s["frames"] for s in timing)
AV = avatar.build()
PX0, PY0, PX1, PY1 = 884, 92, 1244, 620  # painel do avatar


def base_frame(title):
    def f(p):
        p.rect(0, 0, W, H, fill=BG)
        p.rect(0, 0, W, 64, fill=NAVY)
        p.circ(34, 32, 13, fill=TEAL)
        p.rect(31, 18, 37, 38, fill=(255, 255, 255), r=3)
        p.circ(34, 40, 6, fill=(255, 255, 255))
        p.text(58, 32, "Fretamento Seguro · Logística Conectada", 18, "b", (255, 255, 255), "lm")
        tw = p.tlen(title, 16, "sb") + 32
        p.rect(W - 40 - tw, 16, W - 40, 48, fill=(37, 56, 90), r=16)
        p.text(W - 40 - tw / 2, 33, title, 16, "sb", (255, 255, 255), "mm")
        # painel avatar
        shadow_card(p, PX0, PY0, PX1, PY1, r=18)
        p.ell(PX0 + 40, PY0 + 40, PX1 - 40, PY0 + 360, fill=TEAL_L)
        p.text((PX0 + PX1) / 2, PY1 - 70, "Bernardo Ghenov Paiva", 19, "b", INK, "mm")
        p.text((PX0 + PX1) / 2, PY1 - 42, "Eng. de Software · 8º período", 14, "r", MUTED, "mm")
    return element(W, H, f).convert("RGBA")


def subtitle_img(text):
    def f(p):
        lines = p.wrap(text, 21, "m", 1140)
        h = 24 + len(lines) * 29
        y0 = 82 - h
        p.rect(0, y0, 1200, y0 + h, fill=(15, 23, 38, 235), r=14)
        for i, ln in enumerate(lines):
            p.text(600, y0 + 12 + 14 + i * 29, ln, 21, "m", (255, 255, 255), "mm")
    return element(1200, 84, f)


def mouth_levels(env):
    e = np.array(env)
    ref = np.percentile(e[e > 50], 90) if np.any(e > 50) else 1
    lv = np.clip(e / ref, 0, 1.2)
    lv = np.where(e < 60, 0, lv)
    # suaviza e quantiza
    out, prev = [], 0
    for v in lv:
        q = int(min(4, round(v * 4.2)))
        q = int(round(0.6 * q + 0.4 * prev))
        out.append(q); prev = q
    return out


def render_scene(si, preview_times=None):
    info = timing[si]
    scene = SCENE_CLASSES[si](info)
    base = base_frame(info["title"])
    subs = [(s["start"], s["end"], subtitle_img(s["text"])) for s in info["sents"]]
    mouth = mouth_levels(info["env"])
    offset = sum(timing[k]["frames"] for k in range(si))
    n = info["frames"]

    def frame_at(i):
        t = i / FPS
        fr = base.copy()
        scene.draw(fr, t)
        # avatar
        lvl = mouth[min(i, len(mouth) - 1)]
        gt = (offset + i) / FPS
        blink = 1 if (gt % 3.7) < 0.13 else 0
        bob = 3 * math.sin(gt * 2 * math.pi / 3.4) + (1.5 if lvl >= 3 else 0)
        fr.alpha_composite(AV[(blink, lvl)], (PX0, PY0 + 34 + int(bob)))
        # repinta borda inferior do painel (corta camisa)
        # legenda
        for (a, b, img) in subs:
            if a - 0.05 <= t <= b + 0.35:
                k = min(1, (t - a + 0.05) / 0.2)
                fr.alpha_composite(with_alpha(img, k), (40, 632))
                break
        # progresso
        prog = (offset + i) / TOTAL
        fr.paste((13, 148, 136, 255), (0, 64, int(W * prog), 68))
        return fr

    if preview_times is not None:
        return [frame_at(int(tt * FPS)) for tt in preview_times]

    tmp = f"scene{si}.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        pr.stdin.write(frame_at(i).convert("RGB").tobytes())
    pr.stdin.close()
    if pr.wait() == 0:
        os.replace(tmp, f"scene{si}.mp4")
        print("done", si, n)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        render_scene(int(a))
