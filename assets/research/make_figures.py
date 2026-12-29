"""Draws the figures used in the README. Numbers are copied from the TinyRF-KD repository:
  gates:  README.md, "Integer conversion and hardware"
  brier:  results/wsnds/evidence_completion_20260816/fgds_calibration_10seed_v2/per_seed_metrics.csv
          (column brier_multiclass, routes scratch and rf_kd, rounded to 4 decimals)
  merges: merge dates of the merged pull requests in github.com/nishantharkut's upstream contributions (GitHub search, 29 Dec 2026)
Run: python3 make_figures.py   (writes six SVGs next to this file)"""
import os

FONT = 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Helvetica, Arial, sans-serif'
THEMES = {
    "light": dict(ink="#1f2328", mute="#59636e", rule="#d1d9e0", accent="#bc4c00"),
    "dark":  dict(ink="#f0f6fc", mute="#9198a1", rule="#3d444d", accent="#f0883e"),
}

# seed: (scratch, rf_kd) multiclass Brier score on the 56,301-record test split
BRIER = {
    "Student A": [(0.0375, 0.0196), (0.0304, 0.0201), (0.0324, 0.0210), (0.0358, 0.0215), (0.0313, 0.0194),
                  (0.0301, 0.0202), (0.0332, 0.0196), (0.0318, 0.0197), (0.0387, 0.0196), (0.0316, 0.0199)],
    "Student B": [(0.0295, 0.0188), (0.0268, 0.0154), (0.0280, 0.0143), (0.0285, 0.0180), (0.0266, 0.0146),
                  (0.0289, 0.0146), (0.0280, 0.0125), (0.0289, 0.0178), (0.0249, 0.0161), (0.0325, 0.0190)],
}


# (merge date, project). One entry per merged pull request.
MERGES = [
    ("2026-11-30", "Mifos React"),
    ("2026-12-04", "Mifos React"),
    ("2026-12-19", "Mifos React"),
    ("2026-12-20", "Mifos React"),
    ("2026-12-11", "Mifos Angular"),
    ("2026-12-27", "JoinMarket NG"),
    ("2026-03-02", "ESP Website"),
    ("2026-03-02", "ESP Website"),
    ("2026-03-02", "ESP Website"),
    ("2026-03-02", "ESP Website"),
    ("2026-03-02", "ESP Website"),
    ("2026-03-15", "ESP Website"),
    ("2026-04-01", "ESP Website"),
    ("2026-05-16", "ESP Website"),
    ("2026-08-14", "ESP Website"),
    ("2026-03-19", "openZIM mwoffliner"),
    ("2026-03-19", "openZIM mwoffliner"),
    ("2026-03-25", "openZIM mwoffliner"),
    ("2026-03-27", "openZIM mwoffliner"),
    ("2026-03-27", "openZIM mwoffliner"),
    ("2026-01-11", "Talawa Admin"),
    ("2026-01-15", "Talawa Admin"),
    ("2026-03-18", "erddapy"),
]

def head_(W, H, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-labelledby="t d" font-family=\'{FONT}\'>\n<title id="t">{title}</title>\n<desc id="d">{desc}</desc>')

def gates(t):
    c = THEMES[t]; W, H = 640, 196; PASS, TOTAL = 26, 40
    x0, w, gap = 20, 13.5, 1.5
    o = [head_(W, H, "TinyRF-KD: 26 of 40 compressed models pass the integer-conversion check",
               "Forty model instances: two architectures, two training routes, ten seeds. Twenty-six pass the numerical gates and match "
               "the Python integer reference exactly in native C on all 56,301 test records. Fourteen fail and are kept in the repository."),
         f'<text x="20" y="26" font-size="16" font-weight="600" fill="{c["ink"]}">40 compressed models, 26 pass</text>',
         f'<text x="20" y="46" font-size="12" fill="{c["mute"]}">Two architectures, two training routes, ten seeds, converted to integer arithmetic.</text>']
    for i in range(TOTAL):
        x = x0 + i * (w + gap)
        if i < PASS:
            o.append(f'<rect x="{x:.1f}" y="62" width="{w}" height="34" rx="2" fill="{c["ink"]}"/>')
        else:
            o.append(f'<rect x="{x+1:.1f}" y="63" width="{w-2}" height="32" rx="2" fill="none" stroke="{c["accent"]}" stroke-width="1.5"/>')
    o += [f'<text x="{x0}" y="120" font-size="13" fill="{c["ink"]}">26 pass: native C output equals the Python integer reference on all 56,301 test records.</text>',
          f'<text x="{W-20}" y="140" font-size="13" text-anchor="end" fill="{c["accent"]}">14 fail the gates. They stay in the repo.</text>',
          f'<text x="{x0}" y="164" font-size="12" fill="{c["mute"]}">Replayed on an ESP32-C3 and an Arduino UNO R4 WiFi: all 337,806 predictions match.</text>',
          f'<text x="{x0}" y="{H-8}" font-size="11" fill="{c["mute"]}">The gates were set after seeing the results (post hoc). Source: TinyRF-KD README.</text>',
          '</svg>']
    return "\n".join(o)

def brier(t):
    c = THEMES[t]; W, H = 640, 262
    top, bot = 84, 188
    Y = lambda v: bot - v / 0.04 * (bot - top)
    o = [head_(W, H, "TinyRF-KD: distilled models have a lower Brier score than scratch models in all 10 seeds",
               "For each of two student architectures and ten seeds, the model distilled from the random forest has a lower multiclass Brier "
               "score than the same architecture trained from labels alone. Holm-adjusted p is 0.0078125."),
         f'<text x="20" y="26" font-size="16" font-weight="600" fill="{c["ink"]}">Same network, trained two ways</text>',
         f'<text x="20" y="46" font-size="12" fill="{c["mute"]}">Brier score on the test split, lower is better. One line per seed.</text>']
    for name, xa, xb in [("Student A", 56, 316), ("Student B", 360, 620)]:
        for v in (0.0, 0.01, 0.02, 0.03, 0.04):
            o.append(f'<line x1="{xa}" y1="{Y(v):.1f}" x2="{xb}" y2="{Y(v):.1f}" stroke="{c["rule"]}" stroke-width="1"/>')
            if name == "Student A":
                o.append(f'<text x="{xa-6}" y="{Y(v)+4:.1f}" font-size="11" text-anchor="end" fill="{c["mute"]}">{v:.2f}</text>')
        xl, xr = xa + 70, xb - 70
        o.append(f'<text x="{(xa+xb)/2}" y="70" font-size="13" font-weight="600" text-anchor="middle" fill="{c["ink"]}">{name}</text>')
        for s_, r in BRIER[name]:
            o.append(f'<line x1="{xl}" y1="{Y(s_):.1f}" x2="{xr}" y2="{Y(r):.1f}" stroke="{c["mute"]}" stroke-width="1.2" stroke-opacity="0.55"/>')
            o.append(f'<circle cx="{xl}" cy="{Y(s_):.1f}" r="3.2" fill="{c["mute"]}"/>')
            o.append(f'<circle cx="{xr}" cy="{Y(r):.1f}" r="3.2" fill="{c["accent"]}"/>')
        o.append(f'<text x="{xl}" y="{bot+18}" font-size="12" text-anchor="middle" fill="{c["mute"]}">From labels</text>')
        o.append(f'<text x="{xr}" y="{bot+18}" font-size="12" text-anchor="middle" fill="{c["accent"]}">Distilled (RF-KD)</text>')
    o += [f'<text x="20" y="{H-26}" font-size="11" fill="{c["mute"]}">Lower for the distilled model in all 10 seeds for both students (Holm-adjusted p = 0.0078).</text>',
          f'<text x="20" y="{H-10}" font-size="11" fill="{c["mute"]}">Loss weighting also differs between the routes, so the gain is not credited to calibration alone.</text>',
          '</svg>']
    return "\n".join(o)

def merges(t):
    import datetime as dt
    c = THEMES[t]; W = 640
    projects = ["Mifos React","Mifos Angular","JoinMarket NG","ESP Website","openZIM mwoffliner","Talawa Admin","erddapy"]
    top, step = 76, 46
    bottom = top + step * (len(projects) - 1) + 24
    H = bottom + 48
    x0, x1 = 176, 620
    d0 = dt.date(2026, 1, 1); span = (dt.date(2026, 12, 31) - d0).days
    X = lambda d: x0 + (dt.date.fromisoformat(d) - d0).days / span * (x1 - x0)
    total = len(MERGES)
    counts = {p: sum(1 for _, q in MERGES if q == p) for p in projects}
    detail = ", ".join(f"{p} {counts[p]}" for p in projects)
    o = [head_(W, H, f"{total} merged upstream pull requests in {len(projects)} repositories, 2026",
               f"Timeline of merge dates by repository: {detail}."),
         f'<text x="20" y="26" font-size="16" font-weight="600" fill="{c["ink"]}">{total} merged upstream pull requests, {len(projects)} repositories</text>',
         f'<text x="20" y="44" font-size="12" fill="{c["mute"]}">One dot per merge, at its date. Nearby dots are stacked vertically.</text>']
    for m in range(12):
        x = X(f"2026-{m+1:02d}-01")
        o.append(f'<line x1="{x:.1f}" y1="{top-24}" x2="{x:.1f}" y2="{bottom}" stroke="{c["rule"]}" stroke-width="1"/>')
        o.append(f'<text x="{x+2:.1f}" y="{bottom+16}" font-size="10" fill="{c["mute"]}">{["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][m]}</text>')
    o.append(f'<line x1="{x1}" y1="{top-24}" x2="{x1}" y2="{bottom}" stroke="{c["rule"]}" stroke-width="1"/>')
    for i, p in enumerate(projects):
        y = top + i * step
        o.append(f'<text x="20" y="{y+4}" font-size="12" fill="{c["ink"]}">{p}</text>')
        o.append(f'<text x="{x0-12}" y="{y+4}" font-size="12" text-anchor="end" fill="{c["mute"]}">{counts[p]}</text>')
        placed = []
        for d, q in sorted(MERGES):
            if q != p:
                continue
            x = X(d)
            # Keep the actual date on the x-axis, using separate vertical
            # positions only when dots would otherwise collide.
            for offset in (0, -9, 9, -18, 18):
                yy = y + offset
                if all((x - px)**2 + (yy - py)**2 >= 8**2 for px, py in placed):
                    break
            else:
                raise ValueError(f"Too many nearby merges in {p}: {d}")
            placed.append((x, yy))
            colour = c["accent"] if p in ("Mifos React", "Mifos Angular", "JoinMarket NG") else c["ink"]
            o.append(f'<circle cx="{x:.1f}" cy="{yy}" r="3.5" fill="{colour}"><title>{p}: {d}</title></circle>')
    o.append(f'<text x="20" y="{H-8}" font-size="11" fill="{c["mute"]}">Merge dates from GitHub, 29 Dec 2026. Counts include fixes and maintenance.</text>')
    o.append('</svg>')
    return "\n".join(o)

here = os.path.dirname(os.path.abspath(__file__))
for t in THEMES:
    open(os.path.join(here, f"tinyrf-gates-{t}.svg"), "w").write(gates(t))
    open(os.path.join(here, f"tinyrf-brier-{t}.svg"), "w").write(brier(t))
    open(os.path.join(here, f"oss-merges-{t}.svg"), "w").write(merges(t))
print("wrote 6 svgs")
