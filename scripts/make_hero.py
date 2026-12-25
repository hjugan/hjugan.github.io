# Draws images/hero.svg: a star with a few photons random-walking out of it.
# Step length grows with radius because the star gets less dense outward.
import math, random, sys
random.seed(7)
W = H = 600
cx = cy = 300
R = 230
def step_len(r):
    x = r / R
    rho = max((1 - x**2) ** 3, 1e-3)   # rough density profile, dense core
    return min(7 / rho, 400)
colors = ["#ffd166", "#4cc9f0", "#90e06c", "#f15bb5", "#ffffff"]
paths = []
for c in colors:
    x, y = cx, cy
    pts = [(x, y)]
    while math.hypot(x - cx, y - cy) < R:
        a = random.uniform(0, 2 * math.pi)
        s = step_len(math.hypot(x - cx, y - cy)) * random.expovariate(1)
        x += s * math.cos(a); y += s * math.sin(a)
        pts.append((x, y))
    # once outside, fly straight to the edge of the picture
    dx, dy = x - pts[-2][0], y - pts[-2][1]
    n = math.hypot(dx, dy) or 1
    pts.append((x + dx / n * 500, y + dy / n * 500))
    d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    paths.append(f'<path d="{d}" stroke="{c}" />')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Photons random-walking out of a star">
  <defs>
    <radialGradient id="star">
      <stop offset="0" stop-color="#fffbe6"/>
      <stop offset="0.12" stop-color="#ffd166"/>
      <stop offset="0.3" stop-color="#f3722c"/>
      <stop offset="0.55" stop-color="#9d0208"/>
      <stop offset="0.8" stop-color="#3c096c"/>
      <stop offset="1" stop-color="#10002b"/>
    </radialGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}"/></clipPath>
  </defs>
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#star)"/>
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#ffb347" stroke-width="2.5"/>
  <g clip-path="url(#frame)" fill="none" stroke-width="1.6" stroke-linejoin="round" opacity="0.95">
    {chr(10).join("    " + p for p in paths)}
  </g>
</svg>
'''
open(sys.argv[1], "w").write(svg)
print("points:", sum(p.count("L") for p in paths))
