# REBIRTH — prosty podgląd 3D brył manifold3d (rzut równoległy, bufor głębi, cieniowanie płaskie). Używają: szesciokat_tyl.py, podglad_wiezy_relief.py
import math
import numpy as np
from PIL import Image

def render(czesci, azym, elew, szer, skala, srodek, wys=None, swiatlo=(-0.55, 0.35, 0.75), tlo=(246, 242, 233)):
    """czesci = [(Manifold, '#rrggbb')]; azym 0 = patrzymy w stronę +y; skala = pikseli na mm; srodek = punkt w środku obrazu. Zwraca PIL.Image"""
    wys = wys or szer; ss = 2; W, H, s = szer * ss, wys * ss, skala * ss
    a, e = math.radians(azym), math.radians(elew)
    pr = np.array([math.cos(a), math.sin(a), 0]); wg = np.array([-math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)]); gora = np.cross(pr, wg)
    M = np.stack([pr, gora, -wg]); L = np.array(swiatlo, float); L /= np.linalg.norm(L)
    Z = np.full((H, W), -1e9); C = np.zeros((H, W, 3)); C[:] = tlo
    for m, kol in czesci:
        me = m.to_mesh(); V = (np.asarray(me.vert_properties)[:, :3].astype(float) - np.asarray(srodek, float)) @ M.T
        T = V[np.asarray(me.tri_verts)]; n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); d = np.linalg.norm(n, axis=1)
        ok = (d > 1e-12) & (n[:, 2] > 0); T, n = T[ok], n[ok] / d[ok][:, None]
        rgb = np.array([int(kol[i:i + 2], 16) for i in (1, 3, 5)], float)
        jas = 0.32 + 0.68 * np.clip(n @ L, 0, 1) ** 1.3
        P = T[:, :, :2] * [s, -s] + [W / 2, H / 2]
        for p, t, j in zip(P, T, jas):
            x0, y0 = np.maximum(np.floor(p.min(0)).astype(int), 0); x1, y1 = np.minimum(np.ceil(p.max(0)).astype(int), [W - 1, H - 1])
            if x1 < x0 or y1 < y0: continue
            (ax, ay), (bx, by), (cx, cy) = p; den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(den) < 1e-9: continue
            Y, X = np.mgrid[y0:y1 + 1, x0:x1 + 1] + 0.5
            u = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / den; v = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / den; w = 1 - u - v
            z = u * t[0, 2] + v * t[1, 2] + w * t[2, 2]; o = Z[y0:y1 + 1, x0:x1 + 1]
            wid = (u >= -1e-6) & (v >= -1e-6) & (w >= -1e-6) & (z > o)
            o[wid] = z[wid]; C[y0:y1 + 1, x0:x1 + 1][wid] = rgb * j
    return Image.fromarray(np.clip(C, 0, 255).astype(np.uint8)).resize((szer, wys), Image.LANCZOS)
