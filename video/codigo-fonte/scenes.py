import math
from PIL import Image
from gfx import *
from base_scenes import heading, card, pill, icon_chip, icon_wifi, icon_cloud, icon_phone, Scene, CX0

PURPLE = (124, 58, 237)
PURPLE_L = (237, 233, 254)


def truck(p, x, y, s=1.0, box=(255, 255, 255), cab=BLUE, wheel=(30, 36, 48), dashed=False):
    # caminhao baú refrigerado: ~ 300*s de largura, 130*s de altura
    def R(a, b, c, d, **k): p.rect(x + a * s, y + b * s, x + c * s, y + d * s, **k)
    if dashed:
        for i in range(0, 200, 16):
            p.line([(x + i * s, y), (x + (i + 8) * s, y)], PURPLE, 2)
            p.line([(x + i * s, y + 90 * s), (x + (i + 8) * s, y + 90 * s)], PURPLE, 2)
        p.line([(x, y), (x, y + 90 * s)], PURPLE, 2)
        p.line([(x + 200 * s, y), (x + 200 * s, y + 90 * s)], PURPLE, 2)
        p.line([(x + 206 * s, y + 30 * s), (x + 270 * s, y + 30 * s), (x + 298 * s, y + 70 * s), (x + 298 * s, y + 100 * s), (x + 206 * s, y + 100 * s), (x + 206 * s, y + 30 * s)], PURPLE, 2)
        for cx in (50, 150, 260):
            p.circ(x + cx * s, y + 108 * s, 17 * s, outline=PURPLE, w=2)
        return
    R(0, 0, 200, 92, fill=box, outline=(170, 180, 196), w=2, r=6)
    R(12, 12, 60, 40, fill=(210, 236, 250), r=4)
    p.text(x + 36 * s, y + 26 * s, "-18°", 12 * s, "b", BLUE, "mm")
    R(206, 30, 270, 100, fill=cab, r=8)
    p.poly([(x + 270 * s, y + 30 * s), (x + 298 * s, y + 66 * s), (x + 298 * s, y + 100 * s), (x + 270 * s, y + 100 * s)], fill=cab)
    p.poly([(x + 252 * s, y + 38 * s), (x + 270 * s, y + 38 * s), (x + 290 * s, y + 64 * s), (x + 252 * s, y + 64 * s)], fill=(200, 225, 245))
    R(0, 92, 298, 104, fill=(60, 70, 86))
    for cx in (50, 150, 260):
        p.circ(x + cx * s, y + 108 * s, 17 * s, fill=wheel)
        p.circ(x + cx * s, y + 108 * s, 7 * s, fill=(170, 176, 188))


def box_el(w, h, title, lines, icon=None, iconc=INK, main=False, acc=TEAL):
    def f(p):
        shadow_card(p, 0, 0, w - 4, h - 6, fill=(TEAL_L if main else CARD), border=(acc if main else LINE))
        y = 18
        if icon:
            icon(p, (w - 4) / 2, 48, iconc)
            y = 96
        p.text((w - 4) / 2, y + 8, title, 18, "b", INK, "mm")
        for k, ln in enumerate(lines):
            p.text((w - 4) / 2, y + 40 + k * 24, ln, 14.5, "r", MUTED, "mm")
    return element(w, h, f)


def arrow_el(w=40, h=30, c=MUTED):
    return element(w, h, lambda p: p.arrow(3, h / 2, w - 4, h / 2, c, 3, 10))


def icon_truck(p, cx, cy, c=BLUE):
    truck(p, cx - 30, cy - 16, 0.2, cab=c)


def icon_lock(p, cx, cy, c=TEAL):
    p.arc(cx - 13, cy - 30, cx + 13, cy - 2, 180, 360, fill=c, w=5)
    p.line([(cx - 13, cy - 16), (cx - 13, cy - 6)], c, 5)
    p.line([(cx + 13, cy - 16), (cx + 13, cy - 6)], c, 5)
    p.rect(cx - 20, cy - 8, cx + 20, cy + 24, fill=c, r=5)
    p.circ(cx, cy + 6, 4, fill=(255, 255, 255))


def icon_brain(p, cx, cy, c=PURPLE):
    for dx, dy, r in ((-10, -8, 14), (10, -8, 14), (-12, 8, 13), (12, 8, 13), (0, 0, 12)):
        p.circ(cx + dx, cy + dy, r, fill=c)
    p.line([(cx, cy - 20), (cx, cy + 20)], (255, 255, 255), 2.5)


def icon_heart(p, cx, cy, c=RED):
    p.circ(cx - 9, cy - 6, 11, fill=c)
    p.circ(cx + 9, cy - 6, 11, fill=c)
    p.poly([(cx - 20, cy - 2), (cx + 20, cy - 2), (cx, cy + 22)], fill=c)
    p.rect(cx - 2.5, cy - 12, cx + 2.5, cy + 4, fill=(255, 255, 255))
    p.rect(cx - 8, cy - 6.5, cx + 8, cy - 1.5, fill=(255, 255, 255))


# ===================================================================
class S0(Scene):
    def setup(self):
        T = self.T
        self.els += [
            El(pill("DESAFIO 2  ·  PROJETO FINAL", TEAL, TEAL_L, 14), 60, 112, 0.1),
            El(element(800, 140, lambda p: (p.text(0, 0, "Fretamento Seguro", 54, "xb", INK),
                                            p.text(0, 68, "Logística Conectada", 44, "xb", TEAL))), 60, 156, 0.35),
            El(element(760, 60, lambda p: p.para(0, 0, "Caminhões refrigerados monitorados da carga ao motor: nuvem, segurança, IA e modelo de negócio.", 19, "r", MUTED, maxw=740)), 60, 300, T[1] + 0.2),
        ]
        self.els.append(El(card(330, 96, "Desafio 1", "Geladeira de vacinas: fixa, Wi-Fi, um sensor.", TEAL, TEAL_L, 18, 14), 60, 390, T[2] + 0.2, "left"))
        self.els.append(El(arrow_el(56, 30), 400, 422, T[2] + 1.2, "fade"))
        self.els.append(El(card(380, 96, "Desafio 2", "Frota refrigerada: estrada, 4G, IA e negócio.", BLUE, BLUE_L, 18, 14), 466, 390, T[2] + 1.6, "left"))
        x = 60
        for i, (tx, c, l) in enumerate([("Motivação das escolhas", BLUE, BLUE_L), ("Aprendizados", TEAL, TEAL_L), ("Justificativa comercial", AMBER, AMBER_L)]):
            pl = pill(tx, c, l, 16, 16, 36)
            self.els.append(El(pl, x, 530, T[3] + 0.4 + i * 0.5))
            x += pl.width + 12


class S1(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("O problema: perecíveis na estrada"), CX0, 100, 0.1))
        self.els.append(El(card(404, 100, "Baú fora da faixa", "A carga inteira pode ser perdida.", RED, RED_L, 19, 15, "!"), CX0, 350, T[1] + 0.2, "left"))
        self.els.append(El(card(404, 100, "Motor quebra na viagem", "A carga se perde esperando socorro.", AMBER, AMBER_L, 19, 15, "!"), 456, 350, T[1] + 2.5, "left"))
        steps = [("Coletar", TEAL, TEAL_L), ("Enviar à nuvem", BLUE, BLUE_L), ("Proteger", GREEN, GREEN_L), ("Prever falhas", PURPLE, PURPLE_L), ("Ser negócio", AMBER, AMBER_L)]
        for i, (tx, c, l) in enumerate(steps):
            def f(p, tx=tx, c=c, l=l, i=i):
                shadow_card(p, 0, 0, 152, 80, fill=l, border=l)
                p.text(76, 26, str(i + 1), 20, "xb", c, "mm")
                p.text(76, 56, tx, 15, "sb", INK, "mm")
            self.els.append(El(element(156, 86, f), CX0 + i * 166, 480, T[2] + 0.4 + i * 0.6))

    def dyn(self, frame, t):
        def f(p):
            p.rect(0, 0, 820, 210, fill=(226, 236, 246), r=16)
            p.rect(0, 160, 820, 210, fill=(70, 80, 96), r=0)
            p.rect(0, 196, 820, 210, fill=(226, 236, 246))
            off = (t * 160) % 80
            for k in range(-1, 12):
                xx = 820 - (k * 80 + off)
                p.rect(xx, 182, xx + 40, 187, fill=(250, 250, 250))
            truck(p, 260, 42, 1.0)
            # pins de sinal
            ph = (t % 1.5) / 1.5
            for k in range(2):
                r = 14 + ((ph + k / 2) % 1) * 34
                p.arc(560 - r, 50 - r, 560 + r, 50 + r, 220, 320, fill=(37, 99, 235, int(220 * (1 - (r - 14) / 34))), w=3)
            p.circ(560, 50, 6, fill=BLUE)
        frame.alpha_composite(with_alpha(element(820, 214, f), ease((t - 0.3) / 0.6)), (CX0, 150))


class S2(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Arquitetura ponta a ponta", "Caminhão → Conexão segura → Nuvem IoT → Aplicações"), CX0, 100, 0.1))
        blocks = [
            ("1. Caminhão", ["ESP32 + 4G + GPS", "temp. e vibração", "alarme na borda"], icon_truck, BLUE, False),
            ("2. Conexão", ["rede móvel 4G", "MQTT + TLS", "certificado X.509"], icon_lock, TEAL, False),
            ("3. Nuvem IoT", ["ThingsBoard ou", "AWS IoT Core", "histórico e regras"], icon_cloud, TEAL, False),
            ("4. Aplicações", ["dashboard ao vivo", "alertas no celular", "painel do cliente"], icon_phone, AMBER, True),
        ]
        self.bx = [40 + i * 213 for i in range(4)]
        tt = [T[1], T[2], T[3], T[5]]
        for i, (ti, lines, ic, c, main) in enumerate(blocks):
            self.els.append(El(box_el(186, 216, ti, lines, ic, c, main), self.bx[i], 160, tt[i] + 0.1))
            if i < 3:
                self.els.append(El(arrow_el(), self.bx[i] + 180, 252, tt[i + 1] - 0.2, "fade"))
        self.els.append(El(box_el(186, 120, "IA + gêmeo digital", ["risco de falha 0–100%"], None, PURPLE), self.bx[2], 410, T[4] + 0.1))
        self.els.append(El(element(30, 40, lambda p: p.arrow(15, 3, 15, 36, MUTED, 3, 10)), self.bx[2] + 76, 372, T[4] + 0.1, "fade"))
        def elbow(p):
            p.line([(0, 50), (120, 50), (120, 6)], MUTED, 3)
            p.poly([(120, 0), (113, 12), (127, 12)], fill=MUTED)
        self.els.append(El(element(130, 60, elbow), self.bx[2] + 182, 372, T[5] + 0.3, "fade"))
        def band(p):
            shadow_card(p, 0, 0, 818, 52, fill=GREEN_L, border=(160, 220, 180))
            p.text(409, 26, "Segurança e LGPD em todas as camadas", 18, "b", (20, 110, 60), "mm")
        self.els.append(El(element(822, 58, band), CX0, 550, T[5] + 2.0))

    def dyn_unused(self, frame, t):
        t0 = self.T[5] + 1.0
        if t < t0:
            return
        k = ((t - t0) % 3.0) / 3.0
        x = 40 + 93 + k * (3 * 213)
        def dot(p):
            p.circ(12, 12, 9, fill=RED)
            p.circ(12, 12, 4, fill=(255, 255, 255))
        frame.alpha_composite(element(24, 24, dot), (int(x - 12), 140))


class S3(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Módulo 6 · Dashboard ou OTA?"), CX0, 100, 0.1))
        def opt(title, sub, chosen):
            def f(p):
                shadow_card(p, 0, 0, 398, 300, fill=(TEAL_L if chosen else CARD), border=(TEAL if chosen else LINE))
                p.text(28, 44, title, 24, "b", INK, "lm")
                p.para(28, 80, sub, 16, "r", MUTED, maxw=340)
            return element(402, 306, f)
        self.els.append(El(opt("Dashboard em tempo real", "Mapa da frota, temperatura de cada baú, alertas e risco do motor, ao vivo.", False), CX0, 160, T[0] + 0.3))
        self.els.append(El(opt("Atualização OTA", "Atualizar o firmware à distância para corrigir bugs sem recolher o caminhão.", False), 458, 160, T[0] + 1.2))
        self.els.append(El(opt("Dashboard em tempo real", "Mapa da frota, temperatura de cada baú, alertas e risco do motor, ao vivo.", True), CX0, 160, T[1] + 0.2, "fade"))
        self.els.append(El(pill("ESCOLHIDO", (255, 255, 255), TEAL, 14), CX0 + 28, 360, T[1] + 0.4))
        self.els.append(El(pill("2ª FASE", AMBER, AMBER_L, 14), 486, 360, T[2] + 0.3))
        self.els.append(El(element(820, 120, lambda p: p.para(0, 0, "Sem enxergar a temperatura da carga agora, a empresa perde perecíveis hoje.", 22, "sb", INK, maxw=800)), CX0, 490, T[1] + 1.0))
        # screenshots
        def crop(path, box):
            im = Image.open(path).convert("RGB").crop(box)
            return im
        self.shots = [
            (T[3], crop("d_a.png", (60, 20, 1240, 696))),
            (T[5], crop("d_b.png", (60, 20, 1240, 696))),
            (T[6], crop("d_c.png", (60, 236, 1240, 912))),
        ]
        self.frame_bg = element(824, 478, lambda p: shadow_card(p, 0, 0, 820, 472, r=12, fill=(255, 255, 255)))

    def dyn(self, frame, t):
        cur = None
        for (ts, im) in self.shots:
            if t >= ts:
                cur = (ts, im)
        if not cur:
            return
        ts, im = cur
        a = ease((t - ts) / 0.5)
        z = 1.0 + 0.05 * min(1, (t - ts) / 12)
        w, h = im.size
        cw, ch = w / z, h / z
        cx0 = (w - cw) / 2
        cy0 = (h - ch) * 0.3
        sub = im.crop((int(cx0), int(cy0), int(cx0 + cw), int(cy0 + ch))).resize((808, 460), Image.BILINEAR).convert("RGBA")
        layer = Image.new("RGBA", (824, 478), (0, 0, 0, 0))
        layer.alpha_composite(self.frame_bg)
        layer.alpha_composite(sub, (6, 6))
        frame.alpha_composite(with_alpha(layer, a), (CX0, 148))
        if ts == self.shots[0][0]:
            frame.alpha_composite(with_alpha(pill("Protótipo funcional · dados simulados", (255, 255, 255), NAVY, 14), a), (CX0 + 16, 588))


class S4(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Módulo 7 · Segurança e LGPD"), CX0, 100, 0.1))
        def flow(p):
            shadow_card(p, 0, 0, 818, 130)
            truck(p, 30, 22, 0.28)
            p.text(70, 108, "Caminhão", 14, "sb", INK, "mm")
            p.line([(140, 56), (660, 56)], (200, 210, 224), 4)
            p.rect(290, 30, 528, 84, fill=TEAL_L, r=27)
            icon_lock(p, 318, 54, TEAL)
            p.text(345, 46, "MQTT + TLS · porta 8883", 16, "b", TEAL, "lm")
            p.text(345, 70, "certificado X.509 por caminhão", 13, "r", MUTED, "lm")
            icon_cloud(p, 720, 50, TEAL)
            p.text(720, 108, "Nuvem", 14, "sb", INK, "mm")
        self.els.append(El(element(822, 136, flow), CX0, 156, T[2] + 0.2))
        cards = [
            (T[0], CX0, 306, "Localização é dado pessoal", "O motorista é titular dos dados.", BLUE, BLUE_L),
            (T[1], CX0, 412, "LGPD, art. 46", "Medidas de segurança desde a concepção do produto.", BLUE, BLUE_L),
            (T[3], CX0, 518, "Sem senha no código", "Certificado revogável se o aparelho for roubado.", RED, RED_L),
            (T[4], 456, 306, "Dispositivo e nuvem", "Secure Boot, memória criptografada, acesso por perfil.", TEAL, TEAL_L),
            (T[5], 456, 412, "Minimização de dados", "GPS só em jornada; motorista só pelas iniciais.", GREEN, GREEN_L),
        ]
        for (ts, x, y, a, b, c, l) in cards:
            self.els.append(El(card(404, 98, a, b, c, l, 18, 14), x, y, ts + 0.2, "left"))

    def dyn(self, frame, t):
        t0 = self.T[2] + 0.8
        if t < t0:
            return
        k = ((t - t0) % 2.4) / 2.4
        x = CX0 + 150 + k * 500
        def pk(p):
            p.rect(0, 0, 26, 18, fill=RED, r=4)
            p.rect(9, 6, 17, 13, fill=(255, 255, 255), r=1)
        if not (290 - 20 < x - CX0 < 528):
            frame.alpha_composite(element(26, 18, pk), (int(x - 13), 156 + 47))


class S5(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Módulo 8 · IA prevê a falha antes da quebra"), CX0, 100, 0.1))
        self.els.append(El(card(262, 160, "1. Anomalia", "Aprende o normal de cada motor e marca desvios.", PURPLE, PURPLE_L, 17, 14), CX0, 420, T[2] + 0.2))
        self.els.append(El(card(262, 160, "2. Vida útil", "Com o histórico, estima em quantos dias vai falhar.", PURPLE, PURPLE_L, 17, 14), 318, 420, T[3] + 0.2))
        def twin(p):
            shadow_card(p, 0, 0, 262, 155)
            truck(p, 14, 18, 0.34)
            truck(p, 130, 60, 0.34, dashed=True)
            p.text(131, 135, "Gêmeo digital", 16, "b", PURPLE, "mm")
        self.els.append(El(element(266, 161, twin), 596, 420, T[4] + 0.2))

    def dyn(self, frame, t):
        T = self.T
        if t > T[1] + 0.1:
            k = min(1, (t - T[1] - 0.1) / 6)
            a = ease((t - T[1] - 0.1) / 0.5)
            def ch(p):
                shadow_card(p, 0, 0, 536, 246)
                p.text(20, 26, "Vibração do motor (semanas)", 15, "b", INK, "lm")
                X0, X1, Y0, Y1 = 40, 516, 50, 220
                yl = Y0 + 30
                p.line([(X0, yl), (X1, yl)], RED, 2)
                p.text(X0 + 4, yl - 10, "limite fixo (quebra)", 12, "sb", RED, "lm")
                pts = []
                n = int(60 * k)
                for i in range(n + 1):
                    x = X0 + i * (X1 - X0) / 60
                    v = 0.18 + (0.0 if i < 22 else ((i - 22) / 38) ** 1.8 * 0.75) + 0.03 * math.sin(i * 1.7)
                    pts.append((x, Y1 - v * (Y1 - Y0)))
                if len(pts) > 1:
                    p.line(pts, PURPLE, 3)
                if n >= 36:
                    xm = X0 + 36 * (X1 - X0) / 60
                    p.line([(xm, Y0 + 10), (xm, Y1)], AMBER, 2)
                    p.rect(xm - 74, Y1 - 4, xm + 74, Y1 + 18, fill=AMBER_L, r=8)
                    p.text(xm, Y1 + 7, "IA detecta aqui", 12, "b", AMBER, "mm")
            frame.alpha_composite(with_alpha(element(540, 252, ch), a), (CX0, 152))
        if t > T[5] + 0.1:
            a = ease((t - T[5] - 0.1) / 0.5)
            val = 78 * ease((t - T[5] - 0.3) / 2.0)
            def g(p):
                shadow_card(p, 0, 0, 262, 246)
                cx, cy, r = 131, 150, 90
                p.arc(cx - r, cy - r, cx + r, cy + r, 180, 252, fill=GREEN, w=16)
                p.arc(cx - r, cy - r, cx + r, cy + r, 252, 306, fill=AMBER, w=16)
                p.arc(cx - r, cy - r, cx + r, cy + r, 306, 360, fill=RED, w=16)
                ang = math.radians(180 + val * 1.8)
                p.line([(cx, cy), (cx + (r - 22) * math.cos(ang), cy + (r - 22) * math.sin(ang))], INK, 4)
                p.circ(cx, cy, 8, fill=INK)
                p.text(cx, cy + 40, f"{int(val)}%", 30, "xb", RED if val >= 70 else INK, "mm")
                p.text(cx, 24, "Risco de falha", 15, "b", INK, "mm")
                p.text(cx, cy + 72, "acima de 70%: agendar", 12, "m", MUTED, "mm")
            frame.alpha_composite(with_alpha(element(266, 252, g), a), (596, 152))


class S6(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Módulo 9 · A mesma arquitetura na Saúde (IoMT)"), CX0, 100, 0.1))
        self.els.append(El(box_el(250, 200, "Logística", ["frota refrigerada"], icon_truck, BLUE), CX0, 160, T[0] + 0.2))
        self.els.append(El(arrow_el(60, 30), 300, 245, T[0] + 1.0, "fade"))
        self.els.append(El(box_el(250, 200, "Saúde Conectada", ["cadeia de frio (IoMT)"], icon_heart, RED, True, RED), 372, 160, T[0] + 1.4))
        chain = ["Laboratório", "Transporte", "Unidade de saúde"]
        for i, c in enumerate(chain):
            self.els.append(El(pill(c, INK, (255, 255, 255), 16, 18, 40), CX0 + i * 220, 390, T[1] + 0.4 + i * 0.8))
            if i < 2:
                self.els.append(El(arrow_el(44, 30), CX0 + i * 220 + 170, 395, T[1] + 0.8 + i * 0.8, "fade"))
        self.els.append(El(card(404, 96, "Fecha o ciclo do Desafio 1", "O termômetro de vacinas vira um elo da rede.", TEAL, TEAL_L, 17, 14), CX0, 470, T[2] + 0.2, "left"))
        self.els.append(El(card(404, 96, "Também em Smart Cities", "Ônibus urbanos com manutenção preditiva.", AMBER, AMBER_L, 17, 14), 456, 470, T[3] + 0.2, "left"))
        self.els.append(El(element(230, 200, lambda p: (p.para(0, 10, "vacinas · insulina · bolsas de sangue", 16, "sb", MUTED, maxw=220))), 640, 200, T[1] + 0.2))


class S7(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Módulo 10 · Da bancada ao mercado"), CX0, 100, 0.1))
        def big(title, sub, c, l):
            def f(p):
                shadow_card(p, 0, 0, 398, 120, fill=l, border=l)
                p.text(28, 44, title, 26, "xb", c, "lm")
                p.text(28, 84, sub, 15, "r", INK, "lm")
            return element(402, 126, f)
        self.els.append(El(big("PCB própria", "grau automotivo, fabricável em série", BLUE, BLUE_L), CX0, 160, T[1] + 0.2))
        self.els.append(El(big("Homologação Anatel", "obrigatória para vender no Brasil", RED, RED_L), 458, 160, T[1] + 1.5))
        self.els.append(El(element(820, 50, lambda p: p.para(0, 0, "Lei Geral de Telecomunicações (Lei 9.472/1997): produto que transmite por 4G, Wi-Fi ou Bluetooth precisa ser homologado.", 16, "m", MUTED, maxw=810)), CX0, 304, T[2] + 0.2))
        steps = [("PCB própria", "ESP32 + 4G + GPS"), ("Gabinete IP67", "poeira, água, vibração"), ("Testes", "temperatura e EMC"), ("Certificação", "laboratório + OCD"), ("Lote piloto", "transportadora parceira")]
        for i, (a, b) in enumerate(steps):
            def f(p, a=a, b=b, i=i):
                p.circ(20, 20, 18, fill=TEAL)
                p.text(20, 21, str(i + 1), 16, "b", (255, 255, 255), "mm")
                p.text(0, 62, a, 16, "b", INK, "lm")
                p.text(0, 86, b, 13, "r", MUTED, "lm")
            ts = T[3] + 0.3 + i * 0.9 if i < 2 else T[4] + 0.3 + (i - 2) * 1.2
            self.els.append(El(element(160, 110, f), CX0 + i * 166, 420, ts))
            if i < 4:
                self.els.append(El(element(126, 10, lambda p: p.line([(0, 5), (122, 5)], (180, 220, 214), 4)), CX0 + i * 166 + 42, 435, ts + 0.3, "fade"))


class S8(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Justificativa comercial"), CX0, 100, 0.1))
        self.els.append(El(card(820, 92, "Assinatura mensal por caminhão", "Rastreador em comodato + conectividade, nuvem, painel e IA.", TEAL, TEAL_L, 19, 15), CX0, 156, T[1] + 0.2))
        def plan(name, price, items, c, l):
            def f(p):
                shadow_card(p, 0, 0, 260, 200)
                p.text(22, 30, name, 18, "b", c, "lm")
                p.text(22, 70, price, 28, "xb", INK, "lm")
                p.text(22, 98, "por caminhão/mês", 13, "r", MUTED, "lm")
                for k, it in enumerate(items):
                    p.circ(28, 132 + k * 24, 4, fill=c)
                    p.text(40, 132 + k * 24, it, 14, "r", INK, "lm")
            return element(264, 206, f)
        self.els.append(El(plan("Essencial", "R$ 79", ["temperatura e GPS", "dashboard e alertas"], BLUE, BLUE_L), CX0, 268, T[2] + 0.2))
        self.els.append(El(plan("Preditivo", "R$ 129", ["tudo do Essencial", "IA de manutenção"], PURPLE, PURPLE_L), 318, 268, T[2] + 1.4))
        self.els.append(El(element(270, 20, lambda p: p.text(0, 8, "valores ilustrativos (estudo acadêmico)", 12, "m", MUTED, "lm")), CX0, 480, T[2] + 1.8))
        self.els.append(El(card(262, 206, "Por que compram", "Uma carga perdida ou um motor quebrado custa mais que um ano de assinatura da frota.", RED, RED_L, 17, 14), 598, 268, T[3] + 0.2))
        def fly(p):
            shadow_card(p, 0, 0, 818, 96, fill=NAVY, border=NAVY)
            items = ["mais caminhões", "mais dados", "IA melhor", "mais clientes"]
            for i, it in enumerate(items):
                x = 60 + i * 200
                p.text(x + 50, 48, it, 17, "b", (255, 255, 255), "mm")
                if i < 3:
                    p.arrow(x + 126, 48, x + 170, 48, (110, 231, 183), 3, 10)
        self.els.append(El(element(822, 102, fly), CX0, 506, T[4] + 0.2))


class S9(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Aprendizados da jornada"), CX0, 100, 0.1))
        items = [
            (T[1], "Decidir na borda", "Economiza rede e mantém o alarme sem sinal.", TEAL, TEAL_L),
            (T[2], "Segurança desde o início", "LGPD e criptografia não entram no final.", GREEN, GREEN_L),
            (T[3], "Valor está na decisão", "Evitar perda e quebra, não vender dado bruto.", PURPLE, PURPLE_L),
            (T[4], "Produto exige certificação", "PCB, testes e Anatel precisam estar no plano.", AMBER, AMBER_L),
        ]
        for i, (ts, a, b, c, l) in enumerate(items):
            self.els.append(El(card(404, 120, a, b, c, l, 19, 15), CX0 + (i % 2) * 416, 160 + (i // 2) * 136, ts + 0.2, "left"))
        def thanks(p):
            shadow_card(p, 0, 0, 818, 460, fill=CARD)
            p.text(409, 150, "Obrigado!", 64, "xb", TEAL, "mm")
            p.text(409, 230, "Bernardo Ghenov Paiva", 26, "b", INK, "mm")
            p.text(409, 270, "Engenharia de Software · 8º período", 18, "r", MUTED, "mm")
            p.text(409, 330, "Fretamento Seguro · Desafio 2", 16, "m", MUTED, "mm")
        self.els.append(El(element(822, 466, thanks), CX0, 156, T[5] + 4.5, "fade"))


SCENE_CLASSES = [S0, S1, S2, S3, S4, S5, S6, S7, S8, S9]
