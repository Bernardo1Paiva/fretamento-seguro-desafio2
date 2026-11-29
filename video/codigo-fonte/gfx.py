import math
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
SS = 2  # supersample para formas

FONTS = {
    "r": "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
    "m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
    "sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
    "b": "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
    "xb": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
    "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "monob": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
}

@lru_cache(None)
def font(size, w="r"):
    return ImageFont.truetype(FONTS[w], int(round(size)))

# Paleta
BG = (243, 246, 250)
NAVY = (19, 34, 58)
INK = (24, 32, 48)
MUTED = (96, 108, 128)
CARD = (255, 255, 255)
LINE = (214, 221, 232)
TEAL = (13, 148, 136)
TEAL_L = (220, 244, 241)
RED = (220, 53, 69)
RED_L = (253, 228, 231)
BLUE = (37, 99, 235)
BLUE_L = (224, 234, 255)
AMBER = (217, 119, 6)
AMBER_L = (254, 243, 214)
GREEN = (22, 163, 74)
GREEN_L = (220, 252, 231)


class P:
    """Desenho com coordenadas em unidades finais, escalado por s."""
    def __init__(self, img, s=SS):
        self.img = img
        self.d = ImageDraw.Draw(img)
        self.s = s

    def _b(self, *v):
        return [x * self.s for x in v]

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=0, r=0):
        if r:
            self.d.rounded_rectangle(self._b(x0, y0, x1, y1), radius=r * self.s, fill=fill,
                                     outline=outline, width=int(w * self.s))
        else:
            self.d.rectangle(self._b(x0, y0, x1, y1), fill=fill, outline=outline, width=int(w * self.s))

    def ell(self, x0, y0, x1, y1, fill=None, outline=None, w=0):
        self.d.ellipse(self._b(x0, y0, x1, y1), fill=fill, outline=outline, width=int(w * self.s))

    def circ(self, cx, cy, r, **k):
        self.ell(cx - r, cy - r, cx + r, cy + r, **k)

    def poly(self, pts, fill=None, outline=None):
        self.d.polygon([(x * self.s, y * self.s) for x, y in pts], fill=fill, outline=outline)

    def line(self, pts, fill, w=2):
        self.d.line([(x * self.s, y * self.s) for x, y in pts], fill=fill, width=int(round(w * self.s)), joint="curve")

    def arc(self, x0, y0, x1, y1, a0, a1, fill, w=2):
        self.d.arc(self._b(x0, y0, x1, y1), a0, a1, fill=fill, width=int(round(w * self.s)))

    def pie(self, x0, y0, x1, y1, a0, a1, fill):
        self.d.pieslice(self._b(x0, y0, x1, y1), a0, a1, fill=fill)

    def text(self, x, y, s, size, wt="r", fill=INK, anchor="la"):
        self.d.text((x * self.s, y * self.s), s, font=font(size * self.s, wt), fill=fill, anchor=anchor)

    def tlen(self, s, size, wt="r"):
        return self.d.textlength(s, font=font(size * self.s, wt)) / self.s

    def wrap(self, s, size, wt, maxw):
        words, lines, cur = s.split(), [], ""
        for wd in words:
            t = (cur + " " + wd).strip()
            if self.tlen(t, size, wt) <= maxw:
                cur = t
            else:
                lines.append(cur); cur = wd
        if cur:
            lines.append(cur)
        return lines

    def para(self, x, y, s, size, wt="r", fill=INK, maxw=400, lh=1.3, anchor="la"):
        lines = self.wrap(s, size, wt, maxw)
        for i, ln in enumerate(lines):
            self.text(x, y + i * size * lh, ln, size, wt, fill, anchor)
        return len(lines) * size * lh

    def arrow(self, x0, y0, x1, y1, fill, w=2.5, head=9):
        self.line([(x0, y0), (x1, y1)], fill, w)
        a = math.atan2(y1 - y0, x1 - x0)
        p1 = (x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45))
        p2 = (x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45))
        self.poly([(x1, y1), p1, p2], fill=fill)


def element(w, h, fn, ss=SS):
    """Cria uma imagem RGBA w x h desenhada por fn(P) em supersample."""
    img = Image.new("RGBA", (int(w * ss), int(h * ss)), (0, 0, 0, 0))
    fn(P(img, ss))
    return img.resize((int(w), int(h)), Image.LANCZOS)


def shadow_card(p, x0, y0, x1, y1, r=14, fill=CARD, border=LINE):
    p.rect(x0 + 1, y0 + 3, x1 + 1, y1 + 4, fill=(20, 30, 50, 22), r=r)
    p.rect(x0, y0, x1, y1, fill=fill, outline=border, w=1, r=r)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def with_alpha(img, a):
    if a >= 0.999:
        return img
    im = img.copy()
    al = im.getchannel("A").point(lambda v: int(v * a))
    im.putalpha(al)
    return im


class El:
    def __init__(self, img, x, y, t, mode="up", dur=0.5):
        self.img, self.x, self.y, self.t, self.mode, self.dur = img, x, y, t, mode, dur

    def draw(self, frame, t):
        if t < self.t:
            return
        k = ease((t - self.t) / self.dur)
        dy = int((1 - k) * 18) if self.mode == "up" else 0
        dx = int((1 - k) * -24) if self.mode == "left" else 0
        frame.alpha_composite(with_alpha(self.img, k), (int(self.x + dx), int(self.y + dy)))
