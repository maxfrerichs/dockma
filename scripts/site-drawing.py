#!/usr/bin/env python3
"""Writes the isometric geometry of FIG. 1 into site/layouts/_partials/drawing.html.

It calculates parts 2 to 6 (plates, lane blocks, vsock lanes), the blue route,
the laptop's offset, the brackets, the axis, the leaders and the callout spots,
and replaces them in place. The laptop (part 1) and the rest of the file stay
as written. Change the constants below and run it again; a second run changes nothing.

Usage: scripts/site-drawing.py
"""
import pathlib, re, sys
CX = 360
W, D, H = 100, 22, 24          # block: length along u, depth along v, height
S = (W + D + 10) / 2          # half the horizontal pitch of the three lanes
A = S + W / 2 + 8             # plate half-size in plate units
HH = 0.9 * A                  # plate half-height on screen

def P(cy, u, v, z=0): return (CX + u - v, cy + 0.45 * (u + v) - z)
def f(x): return f"{x:.1f}".rstrip("0").rstrip(".")
def poly(*pts): return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"

def plate(cy, t, side_text=None):
    back, right, front, left = P(cy,-A,-A), P(cy,A,-A), P(cy,A,A), P(cy,-A,A)
    dn = lambda p: (p[0], p[1] + t)
    out = [f'<path class="face" d="{poly(back, right, front, left)}"/>',
           f'<path class="face" d="{poly(left, front, dn(front), dn(left))}"/>',
           f'<path class="shade" d="{poly(front, right, dn(right), dn(front))}"/>']
    if side_text:
        out.append(f'<text class="edge" transform="matrix(1 0.45 0 1 {f(left[0])} {f(left[1])})" x="{f(2*A*0.5)}" y="{f(t/2)}">{side_text}</text>')
    return out

def block(cy, u0, v0, label, cls="", w=W, d=D, h=H):
    u1, u2, v1, v2 = u0 - w/2, u0 + w/2, v0 - d/2, v0 + d/2
    c = f' {cls}' if cls else ''
    x, y = P(cy, u1, v2, h)
    return [f'<g class="block{c}">',
            f'<path class="face" d="{poly(P(cy,u1,v1,h), P(cy,u2,v1,h), P(cy,u2,v2,h), P(cy,u1,v2,h))}"/>',
            f'<path class="face" d="{poly(P(cy,u1,v2,h), P(cy,u2,v2,h), P(cy,u2,v2), P(cy,u1,v2))}"/>',
            f'<path class="shade" d="{poly(P(cy,u2,v2,h), P(cy,u2,v1,h), P(cy,u2,v1), P(cy,u2,v2))}"/>',
            f'<text class="tag" transform="matrix(1 0.45 0 1 {f(x)} {f(y)})" x="{f(w/2)}" y="{f(h/2)}">{label}</text>',
            '</g>']

def lanes(cy, labels, classes=("", "on-path", "")):
    """Three blocks side by side on one plate: left, middle (on the axis), right."""
    out = []
    for (s, lab, cls) in zip((-S, 0, S), labels, classes):
        out += block(cy, s, -s, lab, cls)
    return out

K, T5 = 178, 18               # kernel plate centre and thickness
AG, T4 = K + HH + T5 + 56 + HH, 14
DM, T2 = AG + HH + T4 + 66 + HH, 14
LID = DM + HH + T2 + 60       # lid top at the axis
LAPTOP_DY = LID - 655

o = []
def part(n, items): o.append(f'  <g class="part" data-part="{n}">'); o.extend("    " + i for i in items); o.append('  </g>')

# route, bottom to top; each plate drawn after the segment that enters it hides the segment's end
seg = lambda y1, y2: f'  <path class="route" d="M{CX} {f(y1)} L{CX} {f((y1+y2)/2)} L{CX} {f(y2)}" marker-mid="url(#arrow)"/>'
o.append(seg(722 + LAPTOP_DY, DM))
part(2, plate(DM, T2) + lanes(DM, ("shell.sock", "docker.sock", "localhost")))
# vsock: one lane per port, from the dockmad blocks up under the agent plate
lane_x = (CX - 2*S, CX, CX + 2*S)
ports = ("1027", "1024", "1026")
vs = []
for x, p in zip(lane_x, ports):
    y_top = P(DM, 0, 0)[1] - H   # block top at the lane
    vs.append(f'<path class="{"vsock on" if p == "1024" else "vsock"}" d="M{f(x)} {f(y_top)} L{f(x)} {f(AG)}"/>')
    vs.append(f'<text class="port" x="{f(x + 8)}" y="{f((DM - HH + AG + HH + T4) / 2)}">{p}</text>')
o.append(seg(DM - H, AG))
part(3, vs)
part(4, plate(AG, T4) + lanes(AG, ("shell", "relay", "ports")))
o.append(seg(AG - H, K))
part(5, plate(K, T5, "virtiofs · vsock · nftables"))
cont = block(K, -56, -100, "alpine", "on-path container", w=56, d=28, h=30)
part(6, cont + lanes(K, ("sh", "dockerd", "docker-proxy")))
# dockerd starts the container
ax, ay = P(K, -56, -86, 0)
o.append(f'  <path class="route" marker-end="url(#arrow)" d="M{CX} {f(K - H)} L{f(ax)} {f(ay + 3)}"/>')

top = P(K, -56-28, -100-14, 30)[1] - 20
vm_bottom = AG + HH + T4
mac_top = DM - HH
bottom = 1075.4 + LAPTOP_DY + 4
br = (f'  <g class="bracket">\n    <path d="M92 {f(top)} H76 V{f(vm_bottom)} H92"/>\n'
      f'    <text x="58" y="{f((top+vm_bottom)/2)}" transform="rotate(-90 58 {f((top+vm_bottom)/2)})">Linux VM</text>\n'
      f'    <path d="M92 {f(mac_top)} H76 V{f(bottom)} H92"/>\n'
      f'    <text x="58" y="{f((mac_top+bottom)/2)}" transform="rotate(-90 58 {f((mac_top+bottom)/2)})">macOS</text>\n  </g>\n'
      f'  <line class="axis" x1="360" y1="{f(top - 8)}" x2="360" y2="{f(bottom - 40)}"/>')
geo = "\n".join(o)
right = lambda cy, t: (CX + 2*A, cy + t/2)
spots = [(1, (616, 930.4 + LAPTOP_DY), 0), (2, right(DM, T2), 0), (3, (lane_x[2], (DM - H + AG)/2), 0),
         (4, right(AG, T4), 0), (5, right(K, T5), 0), (6, P(K, S + W/2, -S - D/2, H), 0)]
sy = {1: 930.4 + LAPTOP_DY - 20, 2: DM + 28, 3: (DM - H + AG)/2, 4: AG + 28, 5: K + 62, 6: K - 92}
leaders = "\n".join(f'    <line x1="{f(p[0])}" y1="{f(p[1])}" x2="650" y2="{f(sy[n])}"/>' for n, p, _ in spots)
spot = " ".join(f'(slice 662 {f(sy[n])} {32 if n in (2, 4, 5) else -12})' for n, _, _ in spots)
height = 1075.4 + LAPTOP_DY + 14

MARK = "  {{- /* scripts/site-drawing.py writes from here to the leaders. */}}"
path = pathlib.Path(__file__).resolve().parent.parent / "site/layouts/_partials/drawing.html"
s = path.read_text()
s = re.sub(r'<g class="part" data-part="1"[^>]*>', f'<g class="part" data-part="1" transform="translate(0 {f(LAPTOP_DY)})">', s, count=1)
s, n = re.subn(re.escape(MARK.strip()) + r'.*?(?=  <g class="leaders">)', lambda m: MARK.strip() + "\n" + geo + "\n", s, count=1, flags=re.S)
if n != 1:
    sys.exit(f"{path}: marker not found")
s = re.sub(r'  <g class="bracket">.*?<line class="axis"[^>]*/>', lambda m: br.lstrip(), s, count=1, flags=re.S)
s = re.sub(r'<g class="leaders">.*?</g>', lambda m: '<g class="leaders">\n' + leaders + '\n  </g>', s, count=1, flags=re.S)
s = re.sub(r'\$spots := slice .*? \}\}', f'$spots := slice {spot} }}}}', s, count=1)
s = re.sub(r'viewBox="0 0 740 [\d.]+"', f'viewBox="0 0 740 {f(height)}"', s)
path.write_text(s)
