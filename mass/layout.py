"""Сцена «1000 шарик» (пиксели кадра 1080×1920). Каждый ролик — свой вариант трассы (scene(rnd)),
чтобы ролики не были одинаковыми: цвет неона, штырьки, вертушки, место кубка, ширина выхода."""
import math
import os

W, H = 1080, 1920
R = 8.0
NEONS = [(0, 200, 220), (255, 70, 190), (60, 230, 120), (150, 110, 255), (255, 150, 40)]


class Scene:
    def __init__(self, rnd=None, fixed=False):
        r = rnd
        pick = (lambda a, b: (a + b) / 2) if fixed or r is None else r.uniform
        self.neon = NEONS[0] if fixed or r is None else r.choice(NEONS)
        self.hop = (70, 1010, 290, 590)                    # воронка: x0 x1 y0 y1
        ex_c = 540 + (0 if fixed or r is None else r.choice([-90, -45, 0, 0, 45, 90]))
        ex_w = pick(80, 104)
        self.ex = (ex_c - ex_w / 2, ex_c + ex_w / 2)       # выход из воронки
        cup_c = 540 + (0 if fixed or r is None else r.choice([-110, -55, 0, 0, 55, 110]))
        self.cup = (cup_c - 115, cup_c + 115, 1265, 1605)  # кубок изнутри: x0 x1 y_top y_bottom
        self.peg_dx = pick(64, 78)
        self.peg_dy = pick(52, 64)
        self.peg_off = pick(0, 1)
        sp = pick(2.0, 3.2)
        s1 = 1 if fixed or r is None else r.choice([1, -1])
        s2 = -s1 if fixed or r is None or r.random() < 0.7 else s1
        lx = cup_c - 240 + (0 if fixed or r is None else r.uniform(-30, 30))
        rx = cup_c + 240 + (0 if fixed or r is None else r.uniform(-30, 30))
        lx, rx = max(170, lx), min(910, rx)
        self.spin = [(lx, 1215, pick(200, 250), sp * s1, 0.0), (rx, 1215, pick(200, 250), sp * s2, 1.0)]

    def balls(self, n, rnd):
        dx, dy = 2 * R + 0.6, (2 * R + 0.6) * math.sqrt(3) / 2
        pts, row, y = [], 0, self.hop[3] - R - 1
        while len(pts) < n:
            x = self.hop[0] + R + 1 + (dx / 2 if row % 2 else 0)
            while x < self.hop[1] - R - 1 and len(pts) < n:
                pts.append((x + rnd.uniform(-0.3, 0.3), y))
                x += dx
            y -= dy
            row += 1
        return pts

    def pegs(self):
        out, y, row = [], 760, 0
        while y < 1130:
            off = self.peg_dx / 2 if row % 2 else 0
            x = 75 + off + self.peg_off * 10
            while x < 1010:
                out.append((round(x, 1), round(y, 1), 7.0))
                x += self.peg_dx
            y += self.peg_dy
            row += 1
        return out

    def segs(self):
        h, ex = self.hop, self.ex
        x0, x1, yt, yb = self.cup
        return [
            (h[0] - 10, h[2] - 120, h[0] - 10, h[3] + 10), (h[1] + 10, h[2] - 120, h[1] + 10, h[3] + 10),
            (h[0] - 10, h[3] + 10, ex[0], 690), (h[1] + 10, h[3] + 10, ex[1], 690),
            (36, 700, 36, 1330), (1044, 700, 1044, 1330),
            (36, 700, ex[0], 692), (1044, 700, ex[1], 692),
            (x0, yt, x0, yb), (x0, yb, x1, yb), (x1, yb, x1, yt),
        ]

    def spinners(self):
        return self.spin


class MapScene(Scene):
    """«Xarita» (02.12.2026, Kim yutadi?): вместо кубка — стеклянная карта Узбекистана (Natural Earth, uz_outline.json).
    Шарики сыплются через сито с несколькими щелями на всю ширину, штырьки разбрасывают, карта наполняется.
    Верхние края контура (снаружи над ними — небо) открыты, остальные — стенки. Считаются шарики внутри карты."""
    MAP_X0, MAP_X1, MAP_YB = 40.0, 955.0, 1600.0       # низ карты и правый край — вне кнопок и подписи Shorts

    def __init__(self, rnd=None, outline=None):
        super().__init__(rnd)
        import json
        from pathlib import Path
        r = rnd
        src = outline or (Path(__file__).resolve().parent.parent / "uz_outline.json")
        polys = json.load(open(src, encoding="utf-8"))["polygons"]
        ring = max((p[0] for p in polys), key=len)
        k = math.cos(math.radians(41.0))
        lo0 = min(a for a, _ in ring); lo1 = max(a for a, _ in ring)
        la0 = min(b for _, b in ring); la1 = max(b for _, b in ring)
        s = (self.MAP_X1 - self.MAP_X0) / ((lo1 - lo0) * k)
        self.geo = (lo0, la1, k, s)
        self.map_h = (la1 - la0) * s
        self.map_y0 = self.MAP_YB - self.map_h
        self.poly = [self.xy(a, b) for a, b in ring]
        # сито: дно пилой, в каждой ямке щель (шире 2,8 шарика — иначе свод); 3 щели: всё высыпается за ~15–25 с
        n_gap = int(os.environ.get("MAP_GAPS", 3))
        gw = float(os.environ.get("MAP_GW", 0)) or (43 if r is None else r.uniform(41, 45))
        a0, a1 = self.MAP_X0 + 130, self.MAP_X1 - 130
        xs = [a0 + i * ((a1 - a0) / (n_gap - 1)) for i in range(n_gap)]
        if r is not None:
            xs = [x + r.uniform(-30, 30) for x in xs]
        self.saw = float(os.environ.get("MAP_SAW", 90))
        self.gaps = [(x - gw / 2, x + gw / 2) for x in xs]
        self.sieve_y = 560.0
        self.spin = []
        top = self.map_y0
        self.peg_y = (640.0, top - 55)
        self.cup = (self.MAP_X0, self.MAP_X1, top, self.MAP_YB)

    def xy(self, lon, lat):
        lo0, la1, k, s = self.geo
        return (self.MAP_X0 + (lon - lo0) * k * s, self.MAP_YB - self.map_h + (la1 - lat) * s)

    def pegs(self):
        out, y, row = [], self.peg_y[0], 0
        while y < self.peg_y[1]:
            off = self.peg_dx / 2 if row % 2 else 0
            x = 75 + off + self.peg_off * 10
            while x < 1010:
                out.append((round(x, 1), round(y, 1), 7.0))
                x += self.peg_dx
            y += self.peg_dy
            row += 1
        return out

    def map_walls(self):
        """Отрезки контура без «крыши»: край, у которого внешняя сторона смотрит вверх, открыт."""
        P = self.poly
        A = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
        sgn = 1 if A > 0 else -1          # в экранных координатах (y вниз)
        out = []
        for i in range(len(P)):
            (x1, y1), (x2, y2) = P[i], P[(i + 1) % len(P)]
            dx, dy = x2 - x1, y2 - y1
            L = math.hypot(dx, dy)
            if L < 1e-6:
                continue
            nx, ny = (dy / L, -dx / L) if sgn > 0 else (-dy / L, dx / L)   # внешняя нормаль
            if ny < -0.45:                # крыша — открыта
                continue
            out.append((x1, y1, x2, y2))
        return out

    def segs(self):
        h = self.hop
        out = [(h[0] - 10, h[2] - 120, h[0] - 10, self.sieve_y - self.saw + 2), (h[1] + 10, h[2] - 120, h[1] + 10, self.sieve_y - self.saw + 2)]
        ys, sy = self.sieve_y, self.sieve_y - self.saw
        pts = [(h[0] - 10, sy)]
        for k, (a, b) in enumerate(self.gaps):        # дно пилой: от гребня вниз к щели, от щели вверх к гребню
            out.append((pts[-1][0], pts[-1][1], a, ys))
            nxt = self.gaps[k + 1][0] if k + 1 < len(self.gaps) else None
            top = ((b + nxt) / 2, sy) if nxt is not None else (h[1] + 10, sy)
            out.append((b, ys, top[0], top[1]))
            pts.append(top)
        out += self.map_walls()
        return out

    def balls(self, n, rnd):
        dx, dy = 2 * R + 0.6, (2 * R + 0.6) * math.sqrt(3) / 2
        pts, row, y = [], 0, self.sieve_y - self.saw - R - 1
        while len(pts) < n:
            x = self.hop[0] + R + 1 + (dx / 2 if row % 2 else 0)
            while x < self.hop[1] - R - 1 and len(pts) < n:
                pts.append((x + rnd.uniform(-0.3, 0.3), y))
                x += dx
            y -= dy
            row += 1
        return pts
