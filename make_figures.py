"""Write the figure files fig_*.tex of the paper.  Standard library only.

fig_halving applies the halving rule of the proof to three sample sites, fig_iterates
and fig_widths plot explicit functions; the other figures are drawings.
"""
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def write(name, body, options="scale=1"):
    text = "\\begin{tikzpicture}[" + options + "]\n" + "\n".join(body) + "\n\\end{tikzpicture}\n"
    (HERE / name).write_text(text, encoding="utf-8", newline="\n")


def cross(x, y, size=0.12):
    return (f"\\draw[thick] ({x - size:.3f},{y - size:.3f}) -- ({x + size:.3f},{y + size:.3f});"
            f"\\draw[thick] ({x - size:.3f},{y + size:.3f}) -- ({x + size:.3f},{y - size:.3f});")


def line(x1, y1, x2, y2, style="thin"):
    return f"\\draw[{style}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});"


def rect(x1, y1, x2, y2, style="thin", fill=None):
    if fill:
        return f"\\fill[{fill}] ({x1:.3f},{y1:.3f}) rectangle ({x2:.3f},{y2:.3f});"
    return f"\\draw[{style}] ({x1:.3f},{y1:.3f}) rectangle ({x2:.3f},{y2:.3f});"


def dot(x, y, radius=0.07, filled=True):
    command = "\\fill" if filled else "\\draw"
    return f"{command} ({x:.3f},{y:.3f}) circle ({radius});"


def node(x, y, label, anchor=""):
    where = f"[{anchor}]" if anchor else ""
    return f"\\node{where} at ({x:.3f},{y:.3f}) {{{label}}};"


def toric():
    body = [rect(3, 1, 4, 2, fill="gray!40")]
    body += [line(x, -0.4, x, 4.4) for x in range(9)]
    body += [line(-0.4, y, 8.4, y) for y in range(5)]
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        body.append(line(1, 3, 1 + dx, 3 + dy, "line width=2.4pt"))
    body.append(dot(1, 3, 0.1))
    path = [(5, 1), (6, 1), (6, 2), (6, 3), (7, 3)]
    body += [line(*a, *b, "line width=2pt,dashed") for a, b in zip(path, path[1:])]
    body += [cross(5, 1, 0.2), cross(7, 3, 0.2)]
    body += [node(1.35, 3.35, "$A_v$"), node(3.5, 1.5, "$B_f$")]
    write("fig_toric.tex", body, "scale=0.85")


def condition():
    body = [rect(-4, -4, 4, 4, "dashed"), rect(-2, -2, 2, 2)]
    cells = {(i, j) for i in range(-4, 4) for j in range(-3, 3)} - {(-4, -3), (-4, 2), (3, -3), (3, 2), (3, 1)}
    s = 0.45
    for i, j in sorted(cells):
        body.append(rect(i * s + 0.04, j * s + 0.04, (i + 1) * s - 0.04, (j + 1) * s - 0.04, fill="gray!35"))
    for i, j in sorted(cells):
        for side, neighbour in ((((i, j), (i + 1, j)), (i, j - 1)), (((i, j + 1), (i + 1, j + 1)), (i, j + 1)),
                                (((i, j), (i, j + 1)), (i - 1, j)), (((i + 1, j), (i + 1, j + 1)), (i + 1, j))):
            if neighbour not in cells:
                (a, b), (c, d) = side
                body.append(line(a * s, b * s, c * s, d * s, "very thick"))
    body += [node(0, 0.5, "$q$"), node(2, 2, "$B(y,\\rho)$", "above left"), node(4, 4, "$B(y,\\kappa\\rho)$", "above left"),
             dot(0, 0, 0.05), node(0.25, -0.15, "$y$")]
    write("fig_condition.tex", body, "scale=0.6")


def annulus():
    body = [rect(-4, -4, 4, 4), rect(-4.7, -4.7, 4.7, 4.7)]
    inside = [(-2.4, 2.1), (1.3, 0.8), (-0.6, -2.3), (2.6, -1.4), (-2.9, -0.7), (0.4, 2.9)]
    straddle = [(4.05, 1.6), (-1.5, 4.08), (-4.1, -2.4), (2.2, -4.05), (4.02, 4.02)]
    outside = [(5.4, -0.6), (-3.0, 5.35), (1.0, -5.3), (-5.35, 1.2), (4.4, -2.8)]
    for x, y in inside + straddle:
        body.append(f"\\fill[gray] ({x},{y}) circle (0.32);")
    for x, y in outside:
        body.append(f"\\draw ({x},{y}) circle (0.29);")
    body += [node(0, 0, "$Q_t$"), node(-4.7, 3.3, "$\\Delta_t$", "left")]
    write("fig_annulus.tex", body, "scale=0.55")


def segment():
    body = [rect(-3, -0.5, 3, 0.5), rect(-3, -0.5, -1.0, 0.5, fill="gray!45"), rect(1.0, -0.5, 3, 0.5, fill="gray!45"),
            rect(-3, -0.5, 3, 0.5), rect(-4.2, -0.5, -3, 0.5, "dotted"), rect(3, -0.5, 4.2, 0.5, "dotted"),
            rect(-6, -6, 6, 6, "dashed"), dot(0, 0), node(0.0, 0.0, "$z$", "right")]
    body += [cross(-7.2, 1.9), cross(6.9, -4.5), cross(1.5, 7.0)]
    body += ["\\draw[<->] (-3,0.85) -- (3,0.85);", node(0, 0.85, "$\\lambda$", "above"),
             "\\draw[<->] (0,-1.6) -- (6,-1.6);", node(3.0, -1.6, "$\\kappa\\lambda$", "below"),
             "\\draw[<->] (1.0,-0.75) -- (3,-0.75);", node(2.0, -0.75, "$2r$", "below")]
    write("fig_segment.tex", body, "scale=0.5")


def halving(r=1, kappa=1, t=64, sites=((20, 66), (-45, 78), (-10, 40))):
    """Apply the halving rule on the top strip and draw one row per depth."""
    least = 4 * r + 4
    centre_height = t + r / 2
    scale = 12.0 / (2 * t + 2 * r)
    start = -(t + r)

    def bad(a, b):
        z = (a + b) / 2
        return min(max(abs(x - z), abs(y - centre_height)) for x, y in sites) <= kappa * (b - a)

    rows, current = [], [(start, -start)]
    while current:
        rows.append([(a, b, bad(a, b)) for a, b in current])
        following = []
        for a, b, is_bad in rows[-1]:
            if is_bad and b - a > least:
                following += [(a, (a + b) / 2), ((a + b) / 2, b)]
        current = following
    body, leaves = [], []
    for depth, row in enumerate(rows):
        y = -0.75 * depth
        body.append(node(-0.2, y + 0.2, f"$d={depth}$", "left"))
        for a, b, is_bad in row:
            x1, x2 = (a - start) * scale, (b - start) * scale
            if is_bad:
                body.append(rect(x1, y, x2, y + 0.4, fill="gray!70"))
            body.append(rect(x1, y, x2, y + 0.4))
            if not (is_bad and b - a > least):
                leaves.append((a, b, is_bad))
    y = -0.75 * len(rows) - 0.3
    body.append(node(-0.2, y + 0.2, "the cut", "left"))
    for a, b, is_bad in leaves:
        x1, x2 = (a - start) * scale, (b - start) * scale
        if is_bad:
            body.append(rect(x1, y, x2, y + 0.4, fill="gray!70"))
        body.append(rect(x1, y, x2, y + 0.4))
    for x, height in sites:
        u = (x - start) * scale
        body.append(cross(u, 0.85))
        body.append(node(u, 1.0, f"\\small ${abs(height - centre_height):g}$", "above"))
    write("fig_halving.tex", body)
    ordered = sorted((a, b) for a, b, _ in leaves)
    assert ordered[0][0] == start and ordered[-1][1] == -start
    assert all(x[1] == y[0] for x, y in zip(ordered, ordered[1:]))
    assert all(b - a > 2 * r + 2 for a, b, _ in leaves)
    return len(leaves), len(rows)


def iterates(ell=10, log_top=6, last=7):
    width, height, ymax = 10.0, 5.0, 80.0
    sx, sy = width / last, height / ymax
    body = [f"\\draw[->] (0,0) -- ({width + 0.3},0) node[right] {{$k$}};",
            f"\\draw[->] (0,0) -- (0,{height + 0.3}) node[above] {{$\\log_{{10}}$}};"]
    body += [line(k * sx, 0, k * sx, -0.08) + node(k * sx, -0.1, f"\\small {k}", "below") for k in range(last + 1)]
    body += [line(0, v * sy, -0.08, v * sy) + node(-0.1, v * sy, f"\\small {v}", "left") for v in range(20, 81, 20)]
    lower = [(k / 10, 2 ** (k / 10) * math.log10(4)) for k in range(10 * last + 1)]
    upper = [(k, log_top + 2 * k * math.log10(ell)) for k in (0, last)]
    for points, style in ((lower, "very thick"), (upper, "thick,dashed")):
        body.append(f"\\draw[{style}] " + " -- ".join(f"({x * sx:.3f},{y * sy:.3f})" for x, y in points) + ";")
    body += [dot(k * sx, 2 ** k * math.log10(4) * sy) for k in range(last + 1)]
    body += [line(0.6, 4.5, 1.5, 4.5, "very thick"), node(1.5, 4.5, "$4^{2^k}$", "right"),
             line(0.6, 3.9, 1.5, 3.9, "thick,dashed"), node(1.5, 3.9, "$C'\\ell^{2k}R^2/(4C^2)$", "right")]
    write("fig_iterates.tex", body)


def sectors(t=4.0, r=0.3, rho=1.0):
    outer = t + r
    body = [rect(-t, -t, t, t), rect(-outer, -outer, outer, outer), rect(-1, -1, 1, 1, "dashed")]
    body += [cross(x, y) for x, y in ((-0.5, 0.4), (0.3, -0.2), (0.6, 0.6), (-0.2, -0.65))]
    for low, high, horizontal in ((-outer, outer, True), (-t, t, False)):
        parts = math.ceil((high - low) / rho)
        cuts = [low + (high - low) * k / parts for k in range(parts + 1)]
        for side in (-1, 1):
            inner, far = sorted((side * t, side * outer))
            for k, c in enumerate(cuts):
                for a, b in ((c, min(c + 0.18, high)), (max(c - 0.18, low), c)):
                    if b > a:
                        body.append(rect(a, inner, b, far, fill="gray!55") if horizontal
                                    else rect(inner, a, far, b, fill="gray!55"))
                if 0 < k < parts:
                    body.append(line(c, inner, c, far) if horizontal else line(inner, c, far, c))
    body += [rect(-t, -t, t, t), rect(-outer, -outer, outer, outer),
             node(1, -1, "$Q_{R_0}$", "right"), node(0, -2.6, "$Q_t$, $t=4\\kappa\\rho$")]
    write("fig_sectors.tex", body, "scale=0.6")


def horn_cells(columns=10):
    return {i: 2 + math.isqrt(i) for i in range(columns)}


def horn(k=2):
    heights = horn_cells()
    slope = 2.0 ** -k

    def at(i, j):
        return (i, j + slope * i)

    def seg(a, b, style="thin"):
        return line(*at(*a), *at(*b), style)

    def face(i, j):
        corners = (at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1))
        return "\\fill[gray!35] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in corners) + " -- cycle;"

    body = [face(i, j) for i in (6, 7) for j in (1, 2)]
    for i, h in heights.items():
        for j in range(h):
            body += [seg((i, j), (i + 1, j)), seg((i, j + 1), (i + 1, j + 1)),
                     seg((i, j), (i, j + 1)), seg((i + 1, j), (i + 1, j + 1))]
    cut = 4
    body += [seg((cut, j), (cut + 1, j), "line width=2.4pt") for j in range(heights[cut] + 1)]
    for i in range(cut + 1):
        top = max(heights[i], heights[max(i - 1, 0)])
        body += [dot(*at(i, j), radius=0.11) for j in range(top + 1)]
    ring = [(6, 1), (7, 1), (8, 1), (8, 2), (8, 3), (7, 3), (6, 3), (6, 2), (6, 1)]
    body += [seg(a, b, "line width=2.4pt,gray") for a, b in zip(ring, ring[1:])]
    body += [node(4.5, -0.0, "$\\eta$", "below"), node(1.5, -0.3, "$\\Theta$", "below"), node(7.5, 4.375, "$\\Phi$")]
    write("fig_horncut.tex", body, "scale=0.8")


def widths(last=400):
    width, height = 10.0, 5.0
    sx, sy = width / last, height / last
    body = [f"\\draw[->] (0,0) -- ({width + 0.3},0) node[right] {{$i$}};",
            f"\\draw[->] (0,0) -- (0,{height + 0.3});"]
    body += [line(v * sx, 0, v * sx, -0.08) + node(v * sx, -0.1, f"\\small {v}", "below") for v in range(100, last + 1, 100)]
    body += [line(0, v * sy, -0.08, v * sy) + node(-0.1, v * sy, f"\\small {v}", "left") for v in range(100, last + 1, 100)]
    points = [(i, math.ceil(3 * max(1.0, i ** (2 / 3)) - 1e-9) + 4) for i in range(0, last + 1, 2)]
    body.append("\\draw[very thick] " + " -- ".join(f"({x * sx:.3f},{y * sy:.3f})" for x, y in points) + ";")
    body.append(line(0, 0, width, height, "dashed"))
    body += [node(7.4, 1.25, "$h(i)$"), node(7.0, 4.2, "$h=i$")]
    write("fig_widths.tex", body)
    return points[-1]


def corner():
    def low(x):
        return 0.12 * x

    def high(x):
        return 0.12 * x + 1.6 + 0.55 * math.sqrt(x)

    body = []
    for f in (low, high):
        body.append("\\draw[thick] " + " -- ".join(f"({k / 4:.3f},{f(k / 4):.3f})" for k in range(0, 49)) + ";")
    body.append(line(0, low(0), 0, high(0), "thick"))
    body.append(rect(6.2, 1.2, 9.0, 4.0))
    body.append(node(9.0, 1.2, "$W$", "above left"))
    body.append(line(5.5, low(5.5), 5.5, high(5.5), "very thick,dashed"))
    body.append(node(5.5, low(5.5), "column $i_0$", "below"))
    for y in (1.5, 2.1, 2.7):
        body.append(line(5.5, y, 7.6, y + 0.12 * 2.1, "dotted,thick"))
        body.append(line(7.4, y + 0.228 - 0.14, 7.4, y + 0.228 + 0.14, "line width=1.6pt"))
    body.append(node(7.4, 3.15, "$\\eta$", "above"))
    v = (7.8, 1.05)
    body.append(dot(*v, radius=0.1))
    body.append(node(v[0], v[1], "$v$", "right"))
    path = [v, (v[0], low(v[0]))] + [(k / 4, low(k / 4)) for k in range(31, -1, -1)]
    body.append("\\draw[line width=2pt] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in path) + ";")
    body.append(dot(0, 0, radius=0.12))
    body.append(node(0, 0, "$\\iota_k(0,0)$", "below"))
    write("fig_corner.tex", body, "scale=0.95")


def circle(x, y, radius=0.22):
    return f"\\draw[thick] ({x:.3f},{y:.3f}) circle ({radius});"


def path_of(points, style="line width=1.8pt,dashed"):
    return f"\\draw[{style}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in points) + ";"


def moves():
    body = []
    panels = [
        (0.0, [(0, 2), (1, 2), (2, 2), (2, 1)], [(0, 2)], [(2, 1)], "$c(p,\\chi)=0$"),
        (5.0, [(0, 1), (1, 1), (1, 2), (2, 2), (3, 2)], [], [(0, 1), (3, 2)], "$c(p,\\chi)=2$"),
        (10.0, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)], [(0, 0), (3, 2)], [], "$c(p,\\chi)=-2$"),
    ]
    for dx, path, before, after, label in panels:
        body += [line(dx + i, -0.4, dx + i, 3.4, "gray") for i in range(4)]
        body += [line(dx - 0.4, j, dx + 3.4, j, "gray") for j in range(4)]
        body.append(path_of([(dx + x, y) for x, y in path]))
        body += [cross(dx + x, y, 0.2) for x, y in before]
        body += [circle(dx + x, y) for x, y in after]
        body.append(node(dx + 1.5, -0.6, label, "below"))
    write("fig_moves.tex", body, "scale=0.85")


def extend(t=2.2, r=1.0):
    def meets(i, j):
        mids = ((i + 0.5, j), (i + 0.5, j + 1), (i, j + 0.5), (i + 1, j + 0.5))
        return any(max(abs(x), abs(y)) <= t + 1e-9 for x, y in mids)

    cells = {(i, j) for i in range(-5, 5) for j in range(-5, 5) if meets(i, j)}
    body = [rect(i, j, i + 1, j + 1, fill="gray!30") for i, j in sorted(cells)]
    body += [line(v, -3.8, v, 3.8, "gray!70") for v in range(-3, 4)]
    body += [line(-3.8, v, 3.8, v, "gray!70") for v in range(-3, 4)]
    for i, j in sorted(cells):
        for (a, b), neighbour in ((((i, j), (i + 1, j)), (i, j - 1)), (((i, j + 1), (i + 1, j + 1)), (i, j + 1)),
                                  (((i, j), (i, j + 1)), (i - 1, j)), (((i + 1, j), (i + 1, j + 1)), (i + 1, j))):
            if neighbour not in cells:
                body.append(line(*a, *b, "line width=2.2pt"))
    body += [rect(-t, -t, t, t, "thick,dashed"), rect(-t - r, -t - r, t + r, t + r, "thick,dashed")]
    body += [node(0.5, 0.5, "$Q_t$"), node(t + r, -t - r, "$\\Delta_t$", "below right")]
    write("fig_extend.tex", body, "scale=0.75")
    return len(cells)


def corner_strips(t=6.0, r=1.2):
    low = 2.0
    body = [rect(low, t, t + r, t + r), rect(t, low, t + r, t)]
    body.append(rect(t, t - 2.0, t + r, t, fill="gray!50"))
    body.append(rect(t, t - 2.0, t + r, t))
    for x, y in ((2.7, 6.4), (3.4, 6.8), (4.1, 6.3), (4.9, 6.7), (5.5, 6.45)):
        body.append(dot(x, y, 0.09))
    for x, y in ((6.35, 3.5), (6.8, 2.9), (6.45, 2.35), (6.9, 3.8)):
        body.append(dot(x, y, 0.09, filled=False))
    body.append(line(low - 0.4, t, t, t, "dashed"))
    body.append(node(low - 0.4, t, "$x_2=t$", "left"))
    body.append(line(low - 0.4, t - 2.0, t, t - 2.0, "dashed"))
    body.append(node(low - 0.4, t - 2.0, "$x_2=t-2r$", "left"))
    body.append(f"\\draw[<->,thick] (5.2,{t - 2.0:.3f}) -- (5.2,{t:.3f});")
    body.append(node(5.2, t - 1.0, "$2r$", "left"))
    body.append(node(3.6, t + r, "top strip", "above"))
    body.append(node(t + r, 3.0, "right strip", "right"))
    body.append(node(t + r, t - 1.0, "in $K_t$", "right"))
    write("fig_strips.tex", body, "scale=0.9")


def funnel(u=0.37, depths=range(2, 9)):
    width = 10.0
    body = []
    for row, d in enumerate(depths):
        y = -0.62 * row
        half = 5.0 * 2.0 ** -d
        lo, hi = max(0.0, u - half), min(1.0, u + half)
        body.append(line(0, y, width, y, "gray"))
        body.append(line(lo * width, y, hi * width, y, "line width=4pt"))
        body.append(node(0, y, f"$d={d}$", "left"))
        body.append(node(width, y, f"{100 * (hi - lo):.0f}\\%", "right"))
    bottom = -0.62 * (len(depths) - 1) - 0.45
    body.append(line(u * width, 0.35, u * width, bottom, "dotted,thick"))
    body.append(node(u * width, 0.35, "$t=v_2-r/2$", "above"))
    body.append(line(0, bottom, width, bottom))
    body += [node(0, bottom, "$t=R$", "below"), node(width, bottom, "$t=2R$", "below")]
    write("fig_funnel.tex", body, "scale=1")


def series(b=1024, last=11):
    terms = [min(2.0 ** d, b * 2.0 ** -d) for d in range(last + 1)]
    unit = 4.0 / max(terms)
    body = [line(-0.5, 0, 0.8 * last + 0.5, 0)]
    for d, term in enumerate(terms):
        x = 0.8 * d
        body.append(rect(x - 0.28, 0, x + 0.28, term * unit, fill="gray!50"))
        body.append(rect(x - 0.28, 0, x + 0.28, term * unit))
        label = f"{term:g}"
        body.append(node(x, term * unit, "\\scriptsize " + label, "above"))
        body.append(node(x, 0, f"\\small {d}", "below"))
    body.append(node(0.8 * last + 0.5, 0, "$d$", "right"))
    write("fig_series.tex", body)
    total = sum(min(2.0 ** d, b * 2.0 ** -d) for d in range(60))
    return total, 4 * math.sqrt(b)


def pigeonhole():
    body = []
    blocks = ((-2.3, 0.6), (-0.5, 2.0), (0.9, -2.3), (2.0, -0.4))
    spots = ((-0.45, 0.35), (0.4, -0.3))
    for k, dx in enumerate((0.0, 5.8, 11.6)):
        body += [rect(dx - 2.3, -2.3, dx + 2.3, 2.3), rect(dx - 2.0, -2.0, dx + 2.0, 2.0),
                 rect(dx - 0.9, -0.9, dx + 0.9, 0.9, "dashed")]
        if k < 2:
            body += [rect(dx + x, y, dx + x + 0.3, y + 0.3, fill="gray!70") for x, y in blocks]
            x, y = spots[k]
            body.append(cross(dx + x, y, 0.17))
        else:
            (x1, y1), (x2, y2) = spots
            body.append(path_of([(dx + x1, y1), (dx + x2, y1), (dx + x2, y2)]))
            body += [cross(dx + x1, y1, 0.17), cross(dx + x2, y2, 0.17)]
    body += [node(0, -2.4, "$\\chi_1$", "below"), node(5.8, -2.4, "$\\chi_2$", "below"),
             node(11.6, -2.4, "$\\chi_1\\chi_2^{-1}=\\chi_p$", "below"), node(2.9, 0, "and"), node(8.7, 0, "give")]
    write("fig_pigeonhole.tex", body, "scale=0.7")


def radius(c=4, kappa=5):
    sx, sy = 0.9, 0.09
    body = [f"\\draw[->] (0,0) -- ({10.4 * sx:.3f},0) node[right] {{$\\rho$}};",
            f"\\draw[->] (0,0) -- (0,{66 * sy:.3f});"]
    body += [line(v * sx, 0, v * sx, -0.08) + node(v * sx, -0.1, f"\\small {v}", "below") for v in (2, 4, 6, 8, 10)]
    body += [line(0, v * sy, -0.08, v * sy) + node(-0.1, v * sy, f"\\small {v}", "left") for v in (20, 40, 60)]

    def curve(f, lo, hi, style):
        pts = [(lo + (hi - lo) * k / 60, f(lo + (hi - lo) * k / 60)) for k in range(61)]
        return path_of([(x * sx, y * sy) for x, y in pts], style)

    body.append(curve(lambda s: s + c, 1, 10, "very thick"))
    body.append(curve(lambda s: kappa * s, 1, 10, "very thick,dashed"))
    body.append(curve(lambda s: s * s, 1, math.sqrt(64), "very thick,dotted"))
    body += [node(10 * sx, (10 + c) * sy, "$\\rho+4$", "right"), node(10 * sx, 10 * kappa * sy, "$5\\rho$", "right"),
             node(8 * sx, 64 * sy, "$\\rho^2$", "right")]
    write("fig_radius.tex", body)


def neighbourhood():
    body = []
    first = (2.0, 3.0, 1.5, 3.6, 2.4)
    second = (5.6, 4.8, 6.8, 6.2, 5.2)
    for k in range(5):
        y = -1.05 * k
        body.append(f"\\draw ({0.5:.3f},{y:.3f}) -- (8.200,{y - 0.18:.3f}) .. controls (8.200,{y + 0.20:.3f}) .. "
                    f"(8.200,{y + 0.62:.3f}) .. controls (4.000,{y + 0.50:.3f}) .. (0.500,{y + 0.25:.3f}) -- cycle;")
        a, b = first[k], second[k]
        body.append(dot(a, y + 0.14, 0.11))
        body.append(circle(b, y + 0.14, 0.13))
        mark = a if k < 2 else b
        body.append(rect(mark - 0.24, y - 0.10, mark + 0.24, y + 0.38, "very thick"))
        body.append(node(8.2, y + 0.2, f"$\\Omega_{k + 1}$", "right"))
    body.append(rect(0.2, -1.35, 9.2, 0.85, "dashed"))
    body.append(node(9.2, -0.25, "a neighbourhood of $\\chi$ looks here", "right"))
    body.append(node(4.0, -5.0, "$\\vdots$"))
    write("fig_neighbourhood.tex", body, "scale=0.85")


def proofmap():
    def box(name, x, y, text, width=4.1):
        return (f"\\node[draw,rounded corners,align=center,text width={width}cm,font=\\small] ({name}) "
                f"at ({x},{y}) {{{text}}};")

    body = [
        box("H", -3.0, 0.0, "local generation condition \\eqref{eq:H}"),
        box("C", -3.0, -2.2, "Lemma~\\ref{lem:extend} and Lemma~\\ref{lem:cut}: on $D_t$, $\\chi=\\chi_s$ with "
                             "$s\\in P(K_t)$, and a character trivial on $D_t$ is removed inside $Q_t$", 4.6),
        box("B", 3.0, -2.2, "Lemma~\\ref{lem:average}: some $t\\in[R,2R]$ gives few segments"),
        box("S", -3.0, -4.7, "one scale, $t=4\\kappa\\rho$: at most $M$ sectors"),
        box("D", 3.0, -4.7, "Lemma~\\ref{lem:compare}: a ground state violates at most $c_{\\cS}|K_t|$ generators of $\\cS_t$"),
        box("N", 3.0, -6.6, "at most $N$ violated generators"),
        box("T", -1.0, -8.2, "$\\Gamma$ is finite and $T_0$ (Corollary~\\ref{cor:main})", 5.2),
    ]
    body += ["\\draw[->] (H) -- (C);", "\\draw[->] (C) -- (S);", "\\draw[->] (C) -- (D);", "\\draw[->] (D) -- (N);",
             "\\draw[->] (B.east) .. controls (6.4,-3.2) and (6.4,-5.6) .. (N.north east);",
             "\\draw[->] (N) -- (T);", "\\draw[->] (S) -- (T);"]
    write("fig_proofmap.tex", body)


def four_sectors():
    body = []
    for k, (star, plaquette) in enumerate(((False, False), (True, False), (False, True), (True, True))):
        dx = 3.8 * k
        if plaquette:
            body.append(rect(dx + 1, 1, dx + 2, 2, fill="gray!55"))
        body += [line(dx + i, -0.3, dx + i, 2.3, "gray") for i in range(3)]
        body += [line(dx - 0.3, j, dx + 2.3, j, "gray") for j in range(3)]
        if star:
            body.append(path_of([(dx + 0.0, 1.0), (dx + 0.0, 2.0), (dx - 0.0, 3.0)], "very thick,dashed"))
            body.append(cross(dx, 1, 0.2))
        if plaquette:
            body.append(path_of([(dx + 1.5, 1.5), (dx + 2.5, 1.5), (dx + 3.0, 1.5)], "very thick,dotted"))
        label = ("nothing", "one star", "one plaquette", "one of each")[k]
        body.append(node(dx + 1, -0.45, label, "below"))
    write("fig_foursectors.tex", body, "scale=0.8")


if __name__ == "__main__":
    toric()
    condition()
    annulus()
    segment()
    print("halving: segments, rows", halving())
    iterates()
    sectors()
    horn()
    print("widths: last point", widths())
    corner()
    moves()
    print("extend: plaquettes", extend())
    corner_strips()
    funnel()
    print("series: sum, bound", series())
    pigeonhole()
    radius()
    neighbourhood()
    proofmap()
    four_sectors()
