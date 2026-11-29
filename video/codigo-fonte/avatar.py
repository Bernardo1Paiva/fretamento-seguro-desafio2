from PIL import Image
from gfx import P, element

AW, AH = 360, 400
SKIN = (154, 94, 52)
SKIN_D = (128, 76, 40)
SKIN_DD = (110, 64, 34)
HAIR = (18, 16, 16)
SHIRT = (35, 74, 122)
SHIRT_D = (26, 58, 98)


def base(p):
    # ombros / camisa polo
    p.rect(30, 320, 330, 470, fill=SHIRT, r=80)
    p.ell(150, 300, 210, 350, fill=SKIN_D)
    p.poly([(150, 322), (210, 322), (180, 372)], fill=SKIN_D)
    p.poly([(136, 318), (180, 372), (156, 336)], fill=SHIRT_D)
    p.poly([(224, 318), (180, 372), (204, 336)], fill=SHIRT_D)
    p.line([(180, 372), (180, 420)], SHIRT_D, 2)
    p.circ(180, 392, 3, fill=(230, 236, 245))
    p.circ(180, 410, 3, fill=(230, 236, 245))
    # pescoco
    p.rect(152, 262, 208, 330, fill=SKIN_D)
    p.ell(150, 280, 210, 312, fill=SKIN_DD)
    # orelhas
    for x0 in (100, 234):
        p.ell(x0, 178, x0 + 26, 232, fill=SKIN)
        p.ell(x0 + 7, 190, x0 + 19, 220, fill=SKIN_D)
    # cabelo (atras)
    p.ell(104, 86, 256, 214, fill=HAIR)
    # rosto
    p.ell(108, 104, 252, 300, fill=SKIN)
    # franja / linha do cabelo
    p.pie(106, 92, 254, 196, 180, 360, fill=HAIR)
    p.poly([(112, 146), (140, 134), (165, 139), (190, 132), (220, 138), (248, 146), (248, 128), (112, 128)], fill=HAIR)
    # costeletas
    p.rect(110, 132, 121, 204, fill=HAIR, r=4)
    p.rect(239, 132, 250, 204, fill=HAIR, r=4)
    # sobrancelhas grossas
    p.poly([(129, 170), (147, 162), (162, 165), (162, 172), (147, 170), (131, 176)], fill=HAIR)
    p.poly([(231, 170), (213, 162), (198, 165), (198, 172), (213, 170), (229, 176)], fill=HAIR)
    # nariz
    p.poly([(180, 194), (170, 228), (176, 232), (184, 232), (190, 228)], fill=SKIN_D)
    p.ell(169, 225, 177, 231, fill=SKIN_DD)
    p.ell(183, 225, 191, 231, fill=SKIN_DD)
    # bochechas suaves
    p.ell(124, 222, 150, 240, fill=(160, 96, 56))
    p.ell(210, 222, 236, 240, fill=(160, 96, 56))
    # bigode
    p.poly([(150, 244), (162, 236), (180, 239), (198, 236), (210, 244), (206, 249),
            (180, 245), (154, 249)], fill=HAIR)
    # ligacao bigode-cavanhaque (estilo "circle beard")
    p.poly([(152, 245), (156, 246), (160, 270), (156, 270)], fill=HAIR)
    p.poly([(208, 245), (204, 246), (200, 270), (204, 270)], fill=HAIR)
    # cavanhaque
    p.poly([(155, 266), (205, 266), (208, 284), (194, 300), (180, 304), (166, 300), (152, 284)], fill=HAIR)


def eyes(p, closed):
    for cx in (146, 214):
        if closed:
            p.arc(cx - 13, 180, cx + 13, 198, 10, 170, fill=(40, 24, 14), w=2.5)
        else:
            p.ell(cx - 13, 180, cx + 13, 197, fill=(246, 242, 236))
            p.circ(cx, 189, 7.5, fill=(14, 10, 8))
            p.circ(cx + 2.5, 186, 2.2, fill=(255, 255, 255))
            p.arc(cx - 13, 179, cx + 13, 197, 200, 340, fill=(30, 18, 10), w=2)


MOUTH_H = [0, 4, 7, 10, 13]


def mouth(p, lvl):
    h = MOUTH_H[lvl]
    if h == 0:
        p.line([(165, 253), (180, 255), (195, 253)], (70, 30, 20), 2.5)
        return
    p.ell(164, 250, 196, 250 + h + 2, fill=(74, 22, 22))
    if h >= 7:
        p.rect(168, 250.5, 192, 253.5, fill=(245, 240, 232), r=1)
    if h >= 10:
        p.ell(172, 250 + h - 4, 188, 250 + h + 1, fill=(180, 70, 70))


def build():
    b = element(AW, AH, base, ss=3)
    eo = element(AW, AH, lambda p: eyes(p, False), ss=3)
    ec = element(AW, AH, lambda p: eyes(p, True), ss=3)
    ms = [element(AW, AH, lambda p, l=l: mouth(p, l), ss=3) for l in range(5)]
    cache = {}
    for e, eimg in ((0, eo), (1, ec)):
        for l in range(5):
            im = b.copy()
            im.alpha_composite(eimg)
            im.alpha_composite(ms[l])
            cache[(e, l)] = im
    return cache


if __name__ == "__main__":
    c = build()
    sheet = Image.new("RGBA", (AW * 5, AH * 2), (243, 246, 250, 255))
    for (e, l), im in c.items():
        sheet.alpha_composite(im, (l * AW, e * AH))
    sheet.convert("RGB").save("avatar_sheet.png")
