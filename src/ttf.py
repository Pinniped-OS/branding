"""Minimal TrueType variable-font outliner: cmap, glyf, hmtx, gvar (with IUP).
Enough to turn a short string into SVG path data at a given weight."""
import struct

class Font:
    def __init__(self, path):
        d = self.d = open(path, "rb").read()
        n = struct.unpack(">H", d[4:6])[0]
        self.T = {}
        for i in range(n):
            tag, _, off, ln = struct.unpack(">4sIII", d[12 + 16 * i:28 + 16 * i])
            self.T[tag.decode()] = off
        h = self.T["head"]
        self.upem = self.u16(h + 18)
        self.long_loca = self.i16(h + 50) == 1
        self.nglyphs = self.u16(self.T["maxp"] + 4)
        self.nhm = self.u16(self.T["hhea"] + 34)
        self._cmap()
        f = self.T["fvar"]
        ao, ac, asz = self.u16(f + 4), self.u16(f + 8), self.u16(f + 10)
        self.axes = []
        for i in range(ac):
            o = f + ao + i * asz
            self.axes.append(tuple(struct.unpack(">iii", self.d[o + 4:o + 16])[k] / 65536 for k in range(3)))

    u16 = lambda s, o: struct.unpack(">H", s.d[o:o + 2])[0]
    i16 = lambda s, o: struct.unpack(">h", s.d[o:o + 2])[0]
    u32 = lambda s, o: struct.unpack(">I", s.d[o:o + 4])[0]

    def _cmap(self):
        c = self.T["cmap"]; self.cmap = {}
        for i in range(self.u16(c + 2)):
            pid, eid, off = struct.unpack(">HHI", self.d[c + 4 + 8 * i:c + 12 + 8 * i])
            st = c + off
            if self.u16(st) == 4 and pid in (0, 3):
                seg = self.u16(st + 6) // 2
                ends, starts = st + 14, st + 16 + seg * 2
                deltas, ros = starts + seg * 2, starts + seg * 4
                for s in range(seg):
                    e, b = self.u16(ends + 2 * s), self.u16(starts + 2 * s)
                    dl, ro = self.i16(deltas + 2 * s), self.u16(ros + 2 * s)
                    for ch in range(b, min(e, 0xFFFE) + 1):
                        if ro == 0: g = (ch + dl) & 0xFFFF
                        else:
                            g = self.u16(ros + 2 * s + ro + 2 * (ch - b))
                            if g: g = (g + dl) & 0xFFFF
                        self.cmap[ch] = g
                return

    def loca(self, g):
        l = self.T["loca"]
        if self.long_loca: return self.u32(l + 4 * g), self.u32(l + 4 * g + 4)
        return self.u16(l + 2 * g) * 2, self.u16(l + 2 * g + 2) * 2

    def advance(self, g):
        hm = self.T["hmtx"]
        return self.u16(hm + 4 * min(g, self.nhm - 1))

    def simple(self, g):
        a, b = self.loca(g)
        if a == b: return [], []
        o = self.T["glyf"] + a
        nc = self.i16(o)
        assert nc >= 0, "composite glyph not supported"
        ends = [self.u16(o + 10 + 2 * i) for i in range(nc)]
        p = o + 10 + 2 * nc
        p += 2 + self.u16(p)
        npts = ends[-1] + 1
        flags = []
        while len(flags) < npts:
            f = self.d[p]; p += 1; flags.append(f)
            if f & 8:
                r = self.d[p]; p += 1; flags += [f] * r
        def coords(short, same):
            nonlocal p
            v, out = 0, []
            for f in flags:
                if f & short:
                    dv = self.d[p]; p += 1; v += dv if f & same else -dv
                elif not f & same:
                    v += self.i16(p); p += 2
                out.append(v)
            return out
        xs = coords(2, 16); ys = coords(4, 32)
        return [[x, y, f & 1] for x, y, f in zip(xs, ys, flags)], ends

    # ---- gvar ----
    def _points(self, p):
        n = self.d[p]; p += 1
        if n == 0: return None, p
        if n & 0x80: n = ((n & 0x7F) << 8) | self.d[p]; p += 1
        pts, v = [], 0
        while len(pts) < n:
            c = self.d[p]; p += 1; cnt = (c & 0x7F) + 1
            for _ in range(cnt):
                if c & 0x80: v += self.u16(p); p += 2
                else: v += self.d[p]; p += 1
                pts.append(v)
        return pts, p

    def _deltas(self, p, n):
        out = []
        while len(out) < n:
            c = self.d[p]; p += 1; cnt = (c & 0x3F) + 1
            if c & 0x80: out += [0] * cnt
            elif c & 0x40:
                out += [self.i16(p + 2 * i) for i in range(cnt)]; p += 2 * cnt
            else:
                out += [struct.unpack(">b", self.d[p + i:p + i + 1])[0] for i in range(cnt)]; p += cnt
        return out, p

    def instance(self, g, coords):
        """Glyph points and advance at normalized axis coords."""
        pts, ends = self.simple(g)
        adv = self.advance(g)
        allp = [[x, y] for x, y, _ in pts] + [[0, 0], [adv, 0], [0, 0], [0, 0]]
        orig = [list(q) for q in allp]
        gv = self.T["gvar"]
        ac, stc, sto, gc, fl, dao = struct.unpack(">HHIHHI", self.d[gv + 4:gv + 20])
        if fl & 1: a, b = self.u32(gv + 20 + 4 * g), self.u32(gv + 24 + 4 * g)
        else: a, b = self.u16(gv + 20 + 2 * g) * 2, self.u16(gv + 22 + 2 * g) * 2
        if a == b: return pts and [[*q, f[2]] for q, f in zip(allp, pts)], ends, adv
        base = gv + dao + a
        tc, doff = self.u16(base), self.u16(base + 2)
        hp, dp = base + 4, base + doff
        shared = None
        if tc & 0x8000: shared, dp = self._points(dp)
        total = [[0.0, 0.0] for _ in allp]
        for _ in range(tc & 0x0FFF):
            size, ti = self.u16(hp), self.u16(hp + 2); hp += 4
            if ti & 0x8000:
                peak = [self.i16(hp + 2 * i) / 16384 for i in range(ac)]; hp += 2 * ac
            else:
                o = gv + sto + (ti & 0x0FFF) * ac * 2
                peak = [self.i16(o + 2 * i) / 16384 for i in range(ac)]
            inter = None
            if ti & 0x4000:
                st = [self.i16(hp + 2 * i) / 16384 for i in range(ac)]; hp += 2 * ac
                en = [self.i16(hp + 2 * i) / 16384 for i in range(ac)]; hp += 2 * ac
                inter = (st, en)
            end = dp + size
            pp = dp
            if ti & 0x2000: ptl, pp = self._points(pp)
            else: ptl = shared
            n = len(allp) if ptl is None else len(ptl)
            dx, pp = self._deltas(pp, n); dy, pp = self._deltas(pp, n)
            dp = end
            s = 1.0
            for i, (pk, v) in enumerate(zip(peak, coords)):
                if pk == 0: continue
                if v == 0 or (v < 0) != (pk < 0): s = 0; break
                if inter:
                    lo, hi = inter[0][i], inter[1][i]
                    if v < lo or v > hi: s = 0; break
                    s *= (v - lo) / (pk - lo) if v < pk else (hi - v) / (hi - pk) if v > pk else 1
                else:
                    if abs(v) > abs(pk): continue
                    s *= v / pk
            if s == 0: continue
            idx = list(range(len(allp))) if ptl is None else ptl
            delta = [[0.0, 0.0] for _ in allp]; touched = [False] * len(allp)
            for k, i in enumerate(idx):
                if i < len(allp): delta[i] = [dx[k], dy[k]]; touched[i] = True
            if ptl is not None: self._iup(delta, touched, orig, ends)
            for i in range(len(allp)):
                total[i][0] += s * delta[i][0]; total[i][1] += s * delta[i][1]
        out = [[orig[i][0] + total[i][0], orig[i][1] + total[i][1], pts[i][2]] for i in range(len(pts))]
        adv2 = (orig[-3][0] + total[-3][0]) - (orig[-4][0] + total[-4][0])
        return out, ends, adv2

    @staticmethod
    def _iup(delta, touched, orig, ends):
        start = 0
        for e in ends:
            idx = list(range(start, e + 1)); start = e + 1
            t = [i for i in idx if touched[i]]
            if not t: continue
            if len(t) == 1:
                for i in idx:
                    if not touched[i]: delta[i] = list(delta[t[0]])
                continue
            for k, a in enumerate(t):
                b = t[(k + 1) % len(t)]
                i = a + 1 if a < idx[-1] else idx[0]
                while i != b:
                    for c in (0, 1):
                        p1, p2 = orig[a][c], orig[b][c]; d1, d2 = delta[a][c], delta[b][c]
                        x = orig[i][c]
                        if p1 == p2: delta[i][c] = d1 if d1 == d2 else 0
                        elif x <= min(p1, p2): delta[i][c] = d1 if p1 < p2 else d2
                        elif x >= max(p1, p2): delta[i][c] = d2 if p1 < p2 else d1
                        else: delta[i][c] = d1 + (x - p1) * (d2 - d1) / (p2 - p1)
                    i = i + 1 if i < idx[-1] else idx[0]

def path(pts, ends, ox, oy, scale):
    """SVG path data; font y-up becomes SVG y-down at baseline oy."""
    P = lambda q: f"{ox + q[0] * scale:.2f} {oy - q[1] * scale:.2f}"
    mid = lambda a, b: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 1]
    out, s = [], 0
    for e in ends:
        c = pts[s:e + 1]; s = e + 1
        if not c: continue
        k = next((i for i, q in enumerate(c) if q[2]), None)
        if k is None: c = [mid(c[-1], c[0])] + c; k = 0
        c = c[k:] + c[:k]
        out.append("M" + P(c[0]))
        i, n = 1, len(c)
        while i <= n:
            q = c[i % n]
            if q[2]: out.append("L" + P(q)); i += 1
            else:
                nx = c[(i + 1) % n]
                end = nx if nx[2] else mid(q, nx)
                out.append("Q" + P(q) + " " + P(end))
                i += 2 if nx[2] else 1
        out.append("Z")
    return "".join(out)
