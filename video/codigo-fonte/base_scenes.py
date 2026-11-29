import math
from gfx import *

CX0, CX1 = 40, 860  # area de conteudo


def heading(text, sub=None):
    def f(p):
        p.text(0, 0, text, 30, "b", INK)
        if sub:
            p.text(0, 42, sub, 17, "r", MUTED)
    return element(820, 70, f)


def card(w, h, title, body=None, color=TEAL, light=TEAL_L, tsize=20, bsize=16, icon=None):
    def f(p):
        shadow_card(p, 0, 0, w - 2, h - 5)
        p.rect(0, 0, 8, h - 5, fill=color, r=4)
        p.rect(4, 0, 10, h - 5, fill=color)
        x = 26
        if icon:
            p.circ(44, (h - 5) / 2, 18, fill=light)
            p.text(44, (h - 5) / 2 + 1, icon, 18, "b", color, "mm")
            x = 74
        if body:
            p.text(x, 14, title, tsize, "b", INK)
            p.para(x, 14 + tsize * 1.45, body, bsize, "r", MUTED, maxw=w - x - 20, lh=1.32)
        else:
            p.text(x, (h - 5) / 2, title, tsize, "sb", INK, "lm")
    return element(w, h, f)


def pill(text, fg, bg, size=15, padx=14, h=32):
    tmp = P(Image.new("RGBA", (10, 10)), 1)
    w = tmp.tlen(text, size, "sb") + padx * 2
    def f(p):
        p.rect(0, 0, w, h, fill=bg, r=h / 2)
        p.text(w / 2, h / 2 + 1, text, size, "sb", fg, "mm")
    return element(w + 1, h + 1, f)


# ---------------- icones ----------------
def icon_chip(p, cx, cy, c=INK):
    p.rect(cx - 22, cy - 22, cx + 22, cy + 22, fill=c, r=5)
    for i in range(4):
        o = -15 + i * 10
        p.rect(cx + o - 2, cy - 30, cx + o + 2, cy - 22, fill=c)
        p.rect(cx + o - 2, cy + 22, cx + o + 2, cy + 30, fill=c)
        p.rect(cx - 30, cy + o - 2, cx - 22, cy + o + 2, fill=c)
        p.rect(cx + 22, cy + o - 2, cx + 30, cy + o + 2, fill=c)
    p.text(cx, cy + 1, "ESP32", 10, "b", (255, 255, 255), "mm")


def icon_wifi(p, cx, cy, c=BLUE):
    for r in (30, 20, 10):
        p.arc(cx - r, cy - r + 10, cx + r, cy + r + 10, 225, 315, fill=c, w=5)
    p.circ(cx, cy + 10, 4.5, fill=c)


def icon_cloud(p, cx, cy, c=TEAL):
    p.circ(cx - 14, cy + 4, 14, fill=c)
    p.circ(cx + 2, cy - 6, 18, fill=c)
    p.circ(cx + 18, cy + 5, 13, fill=c)
    p.rect(cx - 14, cy + 4, cx + 18, cy + 18, fill=c)


def icon_phone(p, cx, cy, c=AMBER):
    p.rect(cx - 16, cy - 28, cx + 16, cy + 28, fill=c, r=6)
    p.rect(cx - 12, cy - 21, cx + 12, cy + 18, fill=(255, 255, 255), r=2)
    p.circ(cx, cy + 23, 2.5, fill=(255, 255, 255))
    p.rect(cx - 8, cy - 14, cx + 8, cy - 8, fill=RED, r=2)


def thermometer(p, x, y, h, label=True):
    # tubo de x..x+40, y..y+h ; bulbo embaixo
    p.rect(x, y, x + 40, y + h, fill=(255, 255, 255), outline=LINE, w=2, r=20)
    p.circ(x + 20, y + h + 10, 32, fill=(255, 255, 255), outline=LINE, w=2)


# ================= CENAS =================
class Scene:
    def __init__(self, info):
        self.info = info
        self.T = [s["start"] for s in info["sents"]]
        self.els = []
        self.setup()

    def setup(self):
        pass

    def dyn(self, frame, t):
        pass

    def draw(self, frame, t):
        for e in self.els:
            e.draw(frame, t)
        self.dyn(frame, t)


class S0(Scene):
    def setup(self):
        T = self.T
        self.els += [
            El(pill("DESAFIO 1  ·  INTERNET DAS COISAS", TEAL, TEAL_L, 14), 60, 120, 0.1),
            El(element(800, 140, lambda p: (p.text(0, 0, "Termômetro Inteligente", 52, "xb", INK),
                                            p.text(0, 66, "de Vacinas", 52, "xb", TEAL))), 60, 168, 0.35),
            El(element(560, 80, lambda p: p.para(0, 0, "Monitoramento da geladeira de vacinas com ESP32, MQTT e processamento na borda (edge computing).", 20, "r", MUTED, maxw=540)), 60, 330, T[1]),
        ]
        def namecard(p):
            shadow_card(p, 0, 0, 520, 100)
            p.circ(52, 50, 30, fill=TEAL_L)
            p.text(52, 51, "BG", 20, "b", TEAL, "mm")
            p.text(100, 22, "Bernardo Ghenov Paiva", 23, "b", INK)
            p.text(100, 58, "Engenharia de Software  ·  8º período", 17, "r", MUTED)
        self.els.append(El(element(524, 106, namecard), 60, 420, 1.0))
        x = 60
        for i, (tx, c, l) in enumerate([("Motivação", BLUE, BLUE_L), ("Escolhas técnicas", TEAL, TEAL_L), ("Desafios", AMBER, AMBER_L)]):
            pl = pill(tx, c, l, 16, 16, 36)
            self.els.append(El(pl, x, 560, T[2] + 0.5 + i * 0.5))
            x += pl.width + 12
        # termometro decorativo
        def th(p):
            thermometer(p, 40, 10, 300)
            p.rect(50, 150, 70, 330, fill=TEAL, r=10)
            p.circ(60, 320, 24, fill=TEAL)
            for i, v in enumerate([12, 8, 4, 0]):
                yy = 40 + i * 80
                p.line([(88, yy), (100, yy)], MUTED, 2)
                p.text(108, yy, f"{v} °C", 15, "m", MUTED, "lm")
        self.els.append(El(element(180, 380, th), 680, 140, 0.6))


class S1(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Por que monitorar a geladeira?"), CX0, 100, 0.1))
        items = [
            ("Faixa segura: 2 °C a 8 °C", "Temperatura exigida para conservar as vacinas.", GREEN, GREEN_L, "OK"),
            ("Fora da faixa: perda de eficácia", "Sem nenhum sinal visível na vacina.", RED, RED_L, "!"),
            ("Prejuízo e risco à saúde", "Pacientes vacinados sem a proteção esperada.", AMBER, AMBER_L, "$"),
            ("Alerta imediato, 24 horas", "A equipe precisa saber na hora.", BLUE, BLUE_L, "24"),
            ("Funcionar offline e leve", "Sem depender da internet e sem sobrecarregar a rede.", TEAL, TEAL_L, "~"),
        ]
        for i, (a, b, c, l, ic) in enumerate(items):
            self.els.append(El(card(560, 84, a, b, c, l, 19, 15, ic), 300, 160 + i * 92, T[i] + 0.2, "left"))
        def th(p):
            thermometer(p, 60, 0, 380)
            # faixa segura 2..8 (escala 0..12 => y)
            def Y(v): return 360 - v * 28
            p.rect(110, Y(8), 125, Y(2), fill=GREEN_L)
            p.rect(110, Y(8), 113, Y(2), fill=GREEN)
            for v in (0, 2, 4, 6, 8, 10, 12):
                p.line([(104, Y(v)), (116, Y(v))], MUTED, 2)
                p.text(130, Y(v), f"{v}°", 14, "m", MUTED, "lm")
            p.text(0, Y(5), "seguro", 13, "sb", GREEN, "lm")
        self.th = element(190, 430, th)
        self.els.insert(1, El(self.th, 60, 160, 0.3, "fade"))

    def dyn(self, frame, t):
        T = self.T
        # temperatura animada: 5 -> sobe a 10 durante a frase 1 -> volta a 5 na frase 3
        v = 5.0
        if t > T[1]:
            v = 5 + 5.5 * ease((t - T[1]) / 2.5)
        if t > T[3]:
            v = 10.5 - 5.5 * ease((t - T[3]) / 2.5)
        if t < 0.3:
            return
        a = ease((t - 0.3) / 0.5)
        col = RED if v > 8 else TEAL
        def merc(p):
            top = 360 - v * 28
            p.rect(70, top, 90, 395, fill=col, r=10)
            p.circ(80, 390, 24, fill=col)
            p.text(80, 391, f"{v:.1f}", 13, "b", (255, 255, 255), "mm")
        frame.alpha_composite(with_alpha(element(190, 430, merc), a), (60, 160))


class S2(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Arquitetura: 4 blocos em cadeia", "Dispositivo → Conexão → Nuvem → Aplicação"), CX0, 100, 0.1))
        blocks = [
            ("1. Dispositivo", ["ESP32 + DHT22", "LED e buzzer", "mede e decide"], icon_chip, INK, TEAL),
            ("2. Conexão", ["Wi-Fi do hospital", "protocolo MQTT", "porta 1883"], icon_wifi, BLUE, BLUE),
            ("3. Nuvem", ["Broker MQTT", "(HiveMQ)", "distribui alertas"], icon_cloud, TEAL, TEAL),
            ("4. Aplicação", ["Painel e celular", "da enfermagem", "recebe o aviso"], icon_phone, AMBER, AMBER),
        ]
        self.bx = [40 + i * 213 for i in range(4)]
        for i, (tt, lines, ic, icc, acc) in enumerate(blocks):
            def f(p, tt=tt, lines=lines, ic=ic, icc=icc, acc=acc, main=(i == 0)):
                shadow_card(p, 0, 0, 178, 255, fill=(TEAL_L if main else CARD), border=(acc if main else LINE))
                ic(p, 89, 62, icc)
                p.text(89, 124, tt, 19, "b", INK, "mm")
                for k, ln in enumerate(lines):
                    p.text(89, 162 + k * 26, ln, 15, "r", MUTED, "mm")
            self.els.append(El(element(182, 262, f), self.bx[i], 200, T[i + 1] + 0.1))
            if i < 3:
                self.els.append(El(element(40, 30, lambda p: p.arrow(3, 15, 34, 15, MUTED, 3, 10)),
                                   self.bx[i] + 180, 315, T[i + 2] - 0.1, "fade"))
        def note(p):
            shadow_card(p, 0, 0, 818, 70, fill=AMBER_L, border=(245, 208, 140))
            p.text(26, 33, "Alarme local (LED + buzzer) continua funcionando mesmo sem internet.", 19, "sb", (120, 64, 4), "lm")
        self.els.append(El(element(822, 76, note), CX0, 500, T[5] + 0.1))

    def dyn(self, frame, t):
        # pacote viajando pela cadeia depois do 4o bloco
        t0 = self.T[4] + 1.0
        if t < t0:
            return
        k = ((t - t0) % 3.0) / 3.0
        x = 40 + 89 + k * (3 * 213)
        def dot(p):
            p.circ(12, 12, 9, fill=RED)
            p.circ(12, 12, 4, fill=(255, 255, 255))
        frame.alpha_composite(element(24, 24, dot), (int(x - 12), 177))


class S3(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Eletrônica: sensor e atuadores"), CX0, 100, 0.1))
        def circuit(p):
            shadow_card(p, 0, 0, 440, 448, fill=(232, 236, 242))
            # ESP32
            p.rect(40, 150, 160, 380, fill=(30, 36, 48), r=8)
            p.rect(60, 165, 140, 215, fill=(150, 156, 168), r=3)
            p.text(100, 190, "ESP32", 16, "b", (30, 36, 48), "mm")
            for i in range(12):
                p.circ(48, 230 + i * 12, 3, fill=(220, 200, 90))
                p.circ(152, 230 + i * 12, 3, fill=(220, 200, 90))
            # DHT22
            p.rect(270, 40, 350, 130, fill=(250, 250, 250), outline=(180, 186, 196), w=2, r=6)
            for i in range(4):
                for j in range(5):
                    p.rect(282 + j * 13, 52 + i * 15, 290 + j * 13, 60 + i * 15, fill=(200, 205, 214), r=2)
            p.text(310, 122, "DHT22", 11, "b", INK, "mm")
            # LED
            p.circ(330, 230, 16, fill=(230, 60, 60))
            p.rect(314, 230, 346, 246, fill=(230, 60, 60))
            # resistor
            p.rect(232, 270, 278, 284, fill=(222, 196, 150), r=6)
            for xx, c in ((242, (140, 80, 30)), (252, (220, 40, 40)), (262, (140, 80, 30))):
                p.rect(xx, 270, xx + 4, 284, fill=c)
            # buzzer
            p.circ(330, 360, 34, fill=(30, 30, 30))
            p.circ(330, 360, 8, fill=(80, 80, 80))
            # fios
            p.line([(152, 230), (240, 230), (240, 135), (300, 135)], (34, 160, 80), 3)   # dados GPIO15
            p.line([(152, 242), (225, 242), (225, 277), (232, 277)], (240, 140, 20), 3)  # GPIO27
            p.line([(278, 277), (330, 277), (330, 246)], (240, 140, 20), 3)
            p.line([(152, 254), (210, 254), (210, 360), (296, 360)], (140, 60, 200), 3)  # GPIO26
            p.text(190, 222, "GPIO 15", 12, "sb", (34, 120, 60), "mm")
            p.text(182, 300, "GPIO 27", 12, "sb", (190, 100, 10), "mm")
            p.text(254, 375, "GPIO 26", 12, "sb", (110, 40, 170), "mm")
            p.text(300, 290, "220 Ω", 12, "sb", MUTED, "lm")
            p.text(100, 420, "Circuito simulado no Wokwi", 13, "m", MUTED, "mm")
        self.els.append(El(element(444, 455, circuit), CX0, 160, T[0] + 0.4, "fade"))
        x, w = 500, 360
        cards = [
            (T[0], 62, "Sensor digital: DHT22", None, TEAL, TEAL_L),
            (T[1], 104, "Digital × analógico", "Digital: valor pronto num único fio. Analógico: depende de ADC, calibração e sofre ruído.", BLUE, BLUE_L),
            (T[2], 62, "−40 a 80 °C  ·  ±0,5 °C", None, TEAL, TEAL_L),
            (T[3], 80, "LED + buzzer", "Aviso visual e sonoro, funcionam sem internet.", RED, RED_L),
            (T[4], 62, "Pinos: 15 · 27 (220 Ω) · 26", None, AMBER, AMBER_L),
            (T[5], 62, "Produção: DS18B20 com sonda", None, MUTED, (235, 238, 243)),
        ]
        y = 160
        for (tt, h, a, b, c, l) in cards:
            self.els.append(El(card(w, h, a, b, c, l, 18, 14), x, y, tt + 0.2, "left"))
            y += h + 8

    def dyn(self, frame, t):
        T = self.T
        if not (T[3] < t < T[5]):
            return
        on = (int((t - T[3]) * 2.5) % 2) == 0
        def fx(p):
            if on:
                p.circ(330, 232, 28, fill=(255, 80, 80, 90))
                p.circ(330, 230, 16, fill=(255, 90, 90))
                p.rect(314, 230, 346, 246, fill=(255, 90, 90))
            ph = (t * 1.6) % 1.0
            for k in range(3):
                r = 40 + ((ph + k / 3) % 1.0) * 40
                a = int(200 * (1 - (r - 40) / 40))
                p.arc(330 - r, 360 - r, 330 + r, 360 + r, -45, 45, fill=(140, 60, 200, a), w=3)
        frame.alpha_composite(element(444, 455, fx), (CX0, 160))


class S4(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Firmware: 1 segundo ou 1 minuto?"), CX0, 100, 0.1))
        def rowbox(title, sub, c, l):
            def f(p):
                shadow_card(p, 0, 0, 818, 78)
                p.text(22, 26, title, 19, "b", c)
                p.text(22, 54, sub, 14, "r", MUTED)
            return element(822, 84, f)
        self.els.append(El(rowbox("A cada 1 minuto  →  escolhido", "1 leitura por minuto: suficiente pela inércia térmica da geladeira", GREEN, GREEN_L), CX0, 160, T[1] + 0.2))
        self.els.append(El(rowbox("A cada 1 segundo", "60 leituras por minuto, quase todas iguais", AMBER, AMBER_L), CX0, 252, T[2] + 0.2))
        def cpu(p):
            shadow_card(p, 0, 0, 818, 96)
            p.text(22, 26, "Leitura contínua, sem pausa", 16, "sb", INK, "lm")
            p.rect(300, 16, 790, 36, fill=(238, 240, 245), r=10)
            p.rect(300, 16, 790, 36, fill=RED, r=10)
            p.text(780, 26, "CPU 100%", 13, "b", (255, 255, 255), "rm")
            p.text(22, 66, "Com intervalo (millis)", 16, "sb", INK, "lm")
            p.rect(300, 56, 790, 76, fill=(238, 240, 245), r=10)
            p.rect(300, 56, 330, 76, fill=GREEN, r=10)
            p.text(340, 66, "CPU livre / baixo consumo", 13, "sb", GREEN, "lm")
        self.els.append(El(element(822, 102, cpu), CX0, 344, T[3] + 0.2))
        code = [
            ("if (millis() - ultimaLeitura < INTERVALO) return;", (40, 40, 40)),
            ("ultimaLeitura = millis();", (40, 40, 40)),
            ("float t = dht.getTempAndHumidity().temperature;", (40, 40, 40)),
            ("// INTERVALO = 60000 ms (1 min)", (110, 120, 135)),
        ]
        def cbox(p):
            shadow_card(p, 0, 0, 540, 142, fill=(30, 36, 48), border=(30, 36, 48))
            p.text(20, 22, "sketch.ino", 13, "sb", (150, 160, 180), "lm")
            for i, (ln, c) in enumerate(code):
                col = (230, 236, 245) if c != (110, 120, 135) else (120, 200, 160)
                p.text(20, 50 + i * 22, ln, 13.5, "mono", col, "lm")
        self.els.append(El(element(544, 148, cbox), CX0, 460, T[4] + 0.2))
        self.els.append(El(card(266, 142, "Simulação: 5 s", "Intervalo reduzido só para a demonstração no vídeo.", BLUE, BLUE_L, 18, 14), 594, 460, T[5] + 0.2, "left"))

    def dyn(self, frame, t):
        T = self.T
        # pulsos de leitura nas linhas
        def ticks(p, n, active, color):
            for i in range(n):
                x = 10 + i * (480 / max(n - 1, 1)) if n > 1 else 250
                on = i == active
                p.rect(x - 2, 8 if on else 14, x + 2, 34 if on else 28, fill=color if on else (210, 216, 226), r=2)
        if t > T[1] + 0.2:
            a = ease((t - T[1] - 0.2) / 0.5)
            act = 0 if ((t * 1.0) % 4) < 0.5 else -1
            frame.alpha_composite(with_alpha(element(500, 42, lambda p: ticks(p, 1, act, GREEN)), a), (CX0 + 300, 177))
        if t > T[2] + 0.2:
            a = ease((t - T[2] - 0.2) / 0.5)
            act = int((t * 15) % 60)
            frame.alpha_composite(with_alpha(element(500, 42, lambda p: ticks(p, 60, act, AMBER)), a), (CX0 + 300, 269))


class S5(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Redes: MQTT em vez de HTTP"), CX0, 100, 0.1))
        cols = [(0, 150), (150, 330), (330, 520)]
        def header(p):
            p.rect(0, 0, 520, 46, fill=NAVY, r=10)
            for (x0, x1), tx in zip(cols, ["Critério", "MQTT", "HTTP"]):
                p.text((x0 + x1) / 2, 23, tx, 17, "b", (255, 255, 255), "mm")
        self.els.append(El(element(522, 48, header), CX0, 160, T[0] + 0.3))
        rows = [
            ("Cabeçalho", "2 bytes", "centenas de bytes"),
            ("Conexão", "sempre aberta", "nova a cada envio"),
            ("Destinatários", "vários (pub/sub)", "só o servidor"),
            ("Entrega", "QoS 0, 1 e 2", "depende da app"),
        ]
        for i, r in enumerate(rows):
            def f(p, r=r):
                p.rect(0, 0, 520, 72, fill=CARD, outline=LINE, w=1, r=8)
                p.rect(150, 0, 330, 72, fill=GREEN_L)
                p.text(14, 36, r[0], 16, "sb", INK, "lm")
                p.text(240, 36, r[1], 16, "b", GREEN, "mm")
                p.text(425, 36, r[2], 15, "r", MUTED, "mm")
            self.els.append(El(element(522, 74, f), CX0, 214 + i * 80, T[i + 1] + 0.2, "left"))
        def ps(p):
            shadow_card(p, 0, 0, 268, 420)
            p.text(134, 30, "Publicar / assinar", 17, "b", INK, "mm")
            icon_chip(p, 134, 90, INK)
            p.arrow(134, 125, 134, 168, MUTED, 2.5)
            p.circ(134, 205, 34, fill=TEAL)
            p.text(134, 206, "Broker", 14, "b", (255, 255, 255), "mm")
            for k, x in enumerate((54, 134, 214)):
                p.arrow(134 + (x - 134) * 0.35, 240, x, 300, MUTED, 2.5)
                icon_phone(p, x, 345, AMBER)
            p.text(134, 400, "um alerta, vários celulares", 13, "m", MUTED, "mm")
        self.els.append(El(element(272, 428, ps), 590, 160, T[3] + 0.2, "fade"))

    def dyn(self, frame, t):
        t0 = self.T[3] + 1.0
        if t < t0:
            return
        k = ((t - t0) % 2.0) / 2.0
        def dots(p):
            if k < 0.4:
                q = k / 0.4
                p.circ(134, 125 + q * 45, 6, fill=RED)
            else:
                q = (k - 0.4) / 0.6
                for x in (54, 134, 214):
                    sx, sy = 134 + (x - 134) * 0.35, 240
                    p.circ(sx + (x - sx) * q, sy + (300 - sy) * q, 6, fill=RED)
        frame.alpha_composite(element(272, 428, dots), (590, 160))


class S6(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Edge computing: o ESP32 decide na borda"), CX0, 100, 0.1))
        def states(p):
            shadow_card(p, 0, 0, 818, 118)
            p.rect(40, 30, 280, 88, fill=GREEN_L, outline=GREEN, w=2, r=29)
            p.text(160, 59, "NORMAL (2–8 °C)", 18, "b", GREEN, "mm")
            p.rect(538, 30, 778, 88, fill=RED_L, outline=RED, w=2, r=29)
            p.text(658, 59, "CRÍTICO", 18, "b", RED, "mm")
            p.arrow(290, 46, 528, 46, MUTED, 2.5)
            p.arrow(528, 74, 290, 74, MUTED, 2.5)
            p.text(409, 36, "envia alerta", 13, "sb", RED, "mm")
            p.text(409, 92, "envia normal", 13, "sb", GREEN, "mm")
        self.els.append(El(element(822, 124, states), CX0, 160, T[1] + 0.2))
        self.els.append(El(pill("Sinal de vida (heartbeat) a cada 15 min", BLUE, BLUE_L, 16, 18, 38), CX0, 296, T[2] + 0.2))
        def lbl(a, b, c):
            def f(p):
                p.text(0, 14, a, 17, "b", INK, "lm")
                p.text(0, 40, b, 14, "r", c, "lm")
            return element(250, 56, f)
        self.els.append(El(lbl("Sem edge (1 msg/s)", "86.400 msgs/dia · ≈ 8,6 MB", RED), CX0, 356, T[3] + 0.1))
        self.els.append(El(lbl("Com edge", "≈ 100 msgs/dia · ≈ 10 KB", GREEN), CX0, 430, T[4] + 0.1))
        def big(p):
            shadow_card(p, 0, 0, 818, 96, fill=NAVY, border=NAVY)
            p.text(40, 48, "−99,9%", 46, "xb", (110, 231, 183), "lm")
            p.text(260, 36, "de tráfego por geladeira", 20, "b", (255, 255, 255), "lm")
            p.text(260, 64, "rede livre e só alertas relevantes", 15, "r", (190, 200, 215), "lm")
        self.els.append(El(element(822, 102, big), CX0, 510, T[5] + 0.2))

    def dyn(self, frame, t):
        T = self.T
        def bar(full, frac, color, txt):
            def f(p):
                p.rect(0, 0, 560, 40, fill=(232, 236, 242), r=10)
                w = max(10, 560 * frac)
                p.rect(0, 0, w, 40, fill=color, r=10)
                p.text(w + 10 if frac < 0.5 else w - 12, 20, txt, 14, "b", color if frac < 0.5 else (255, 255, 255), "lm" if frac < 0.5 else "rm")
            return element(562, 42, f)
        if t > T[3] + 0.3:
            k = ease((t - T[3] - 0.3) / 2.0)
            frame.alpha_composite(bar(1, k, RED, f"{int(86400 * k):,}".replace(",", ".")), (CX0 + 260, 363))
        if t > T[4] + 0.3:
            k = ease((t - T[4] - 0.3) / 1.0)
            frame.alpha_composite(bar(1, 0.0012 * k, GREEN, f"{int(100 * k)}"), (CX0 + 260, 437))
        # pulso do heartbeat
        if t > T[2] + 0.5:
            ph = (t % 1.2) / 1.2
            r = 6 + 10 * ph
            def hb(p):
                p.circ(30, 30, r, fill=(37, 99, 235, int(160 * (1 - ph))))
                p.circ(30, 30, 6, fill=BLUE)
            frame.alpha_composite(element(60, 60, hb), (CX0 + 390, 285))


class S7(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Demonstração no simulador Wokwi"), CX0, 100, 0.1))

    def temp(self, t):
        T = self.T
        v = 5.0
        if t > T[2] + 0.3:
            v = 5 + 5.5 * ease((t - T[2] - 0.3) / 2.5)
        if t > T[4] + 0.3:
            v = 10.5 - 5.5 * ease((t - T[4] - 0.3) / 2.0)
        return v

    def dyn(self, frame, t):
        T = self.T
        if t < 0.3:
            return
        a = ease((t - 0.3) / 0.5)
        v = self.temp(t)
        alert = v > 8
        # log serial
        lines = []
        tt = 0.6
        st = None
        while tt <= t:
            vv = self.temp(tt)
            lines.append((f"Temperatura: {vv:.1f} C", (220, 226, 236)))
            al = vv > 8
            if st is None:
                lines.append(("MQTT -> alerta: NORMAL", (110, 231, 183)))
            elif al != st:
                lines.append((f'MQTT -> alerta: {"CRITICO" if al else "NORMAL"} ({vv:.1f} C)',
                              (255, 120, 130) if al else (110, 231, 183)))
            st = al
            tt += 1.4
        lines = lines[-13:]

        def sim(p):
            shadow_card(p, 0, 0, 440, 455, fill=(232, 236, 242))
            p.rect(14, 14, 426, 50, fill=CARD, r=8)
            p.circ(36, 32, 11, fill=GREEN)
            p.poly([(32, 26), (32, 38), (42, 32)], fill=(255, 255, 255))
            p.text(56, 32, "Simulação em execução", 14, "sb", INK, "lm")
            # ESP32
            p.rect(40, 180, 150, 400, fill=(30, 36, 48), r=8)
            p.rect(58, 195, 132, 240, fill=(150, 156, 168), r=3)
            p.text(95, 218, "ESP32", 15, "b", (30, 36, 48), "mm")
            # DHT22 com valor
            p.rect(250, 70, 340, 165, fill=(250, 250, 250), outline=(180, 186, 196), w=2, r=6)
            p.text(295, 100, "DHT22", 12, "b", MUTED, "mm")
            p.text(295, 135, f"{v:.1f} °C", 20, "xb", RED if alert else TEAL, "mm")
            # LED
            if alert:
                p.circ(320, 252, 28, fill=(255, 80, 80, 90))
            p.circ(320, 250, 16, fill=(255, 70, 70) if alert else (150, 60, 60))
            p.rect(304, 250, 336, 266, fill=(255, 70, 70) if alert else (150, 60, 60))
            p.text(360, 258, "LED", 13, "sb", MUTED, "lm")
            # buzzer
            p.circ(320, 370, 32, fill=(30, 30, 30))
            p.circ(320, 370, 8, fill=(80, 80, 80))
            p.text(372, 372, "Buzzer", 13, "sb", MUTED, "lm")
            if alert:
                ph = (t * 1.8) % 1.0
                for k in range(3):
                    r = 38 + ((ph + k / 3) % 1.0) * 36
                    p.arc(320 - r, 370 - r, 320 + r, 370 + r, 200, 340, fill=(140, 60, 200, int(220 * (1 - (r - 38) / 36))), w=3)
            p.line([(150, 200), (200, 200), (200, 120), (250, 120)], (34, 160, 80), 3)
            p.line([(150, 215), (220, 215), (220, 266), (304, 266)], (240, 140, 20), 3)
            p.line([(150, 230), (190, 230), (190, 370), (288, 370)], (140, 60, 200), 3)
            # status
            p.rect(14, 412, 426, 444, fill=RED_L if alert else GREEN_L, r=8)
            p.text(220, 428, "ESTADO: CRÍTICO" if alert else "ESTADO: NORMAL", 15, "b", RED if alert else GREEN, "mm")

        def serial(p):
            shadow_card(p, 0, 0, 358, 455, fill=(22, 27, 37), border=(22, 27, 37))
            p.text(16, 22, "Monitor serial", 13, "sb", (150, 160, 180), "lm")
            for i, (ln, c) in enumerate(lines):
                txt = ln if len(ln) <= 40 else ln[:39] + "…"
                p.text(16, 52 + i * 29, txt, 11.5, "mono", c, "lm")

        frame.alpha_composite(with_alpha(element(444, 460, sim), a), (CX0, 160))
        frame.alpha_composite(with_alpha(element(362, 460, serial), a), (500, 160))
        if t > T[3]:
            k = ease((t - T[3]) / 0.5)
            def phone(p):
                shadow_card(p, 0, 0, 330, 92, fill=CARD, border=RED)
                p.circ(40, 46, 22, fill=RED_L)
                p.text(40, 47, "!", 22, "xb", RED, "mm")
                p.text(76, 30, "Geladeira 1: CRÍTICO", 17, "b", RED, "lm")
                p.text(76, 60, f"{v:.1f} °C · agora", 14, "r", MUTED, "lm")
            if t < T[4] + 2.6 or alert:
                frame.alpha_composite(with_alpha(element(334, 98, phone), k), (514, 120 + int((1 - k) * -30) + 410))


class S8(Scene):
    def setup(self):
        T = self.T
        self.els.append(El(heading("Desafios e conclusão"), CX0, 100, 0.1))
        self.els.append(El(card(400, 120, "Principal desafio", "Equilibrar rapidez do alerta com economia de processamento e de rede.", AMBER, AMBER_L, 18, 14), CX0, 160, T[0] + 0.2, "left"))
        self.els.append(El(card(400, 104, "Solução", "Leitura por minuto + envio só na mudança de estado.", TEAL, TEAL_L, 18, 14), CX0, 290, T[1] + 0.2, "left"))
        self.els.append(El(card(400, 104, "Configuração", "Bibliotecas no Wokwi e conexão com o broker público.", BLUE, BLUE_L, 18, 14), CX0, 404, T[2] + 0.2, "left"))
        def nxt(p):
            shadow_card(p, 0, 0, 400, 348)
            p.text(24, 32, "Próximos passos", 20, "b", INK, "lm")
            for i, tx in enumerate(["Sensor DS18B20 com sonda", "Bateria de reserva", "Painel com histórico", "QoS 1 e Last Will no MQTT"]):
                y = 90 + i * 62
                p.circ(40, y, 14, fill=TEAL_L)
                p.text(40, y + 1, str(i + 1), 14, "b", TEAL, "mm")
                p.text(66, y, tx, 17, "m", INK, "lm")
        self.els.append(El(element(404, 354, nxt), 460, 160, T[3] + 0.2))
        def concl(p):
            shadow_card(p, 0, 0, 818, 90, fill=NAVY, border=NAVY)
            p.para(26, 22, "Alarme local imediato + alertas remotos via MQTT, com pouca energia e quase nenhuma banda.", 19, "sb", (255, 255, 255), maxw=770)
        self.els.append(El(element(822, 96, concl), CX0, 522, T[4] + 0.2))
        def thanks(p):
            shadow_card(p, 0, 0, 818, 460, fill=CARD)
            p.text(409, 170, "Obrigado!", 64, "xb", TEAL, "mm")
            p.text(409, 250, "Bernardo Ghenov Paiva", 26, "b", INK, "mm")
            p.text(409, 290, "Engenharia de Software · 8º período", 18, "r", MUTED, "mm")
            p.text(409, 350, "Termômetro Inteligente de Vacinas · Desafio 1", 16, "m", MUTED, "mm")
        self.els.append(El(element(822, 466, thanks), CX0, 156, T[5] + 0.1, "fade"))


SCENE_CLASSES = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
