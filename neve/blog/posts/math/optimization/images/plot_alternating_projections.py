"""Generate the two-line projection diagram using only the Python standard library."""

from math import cos, radians, sin, tan
from pathlib import Path


def panel(offset, angle):
    origin_x, origin_y = offset + 45, 265
    theta = radians(angle)
    c, s = cos(theta), sin(theta)

    def point(x, y):
        return f"{origin_x + x:.3f},{origin_y - y:.3f}"

    parts = [
        f'<text x="{offset + 210}" y="32" text-anchor="middle" class="heading">Angle {angle}°</text>',
        f'<path d="M {point(-15, 0)} L {point(340, 0)}" class="constraint"/>',
        f'<path d="M {point(-15, -15 * tan(theta))} L {point(320, 320 * tan(theta))}" class="constraint"/>',
        f'<text x="{origin_x + 328}" y="{origin_y - 320 * tan(theta):.3f}">A</text>',
        f'<text x="{origin_x + 345}" y="{origin_y + 6}">B</text>',
        f'<circle cx="{origin_x}" cy="{origin_y}" r="4" fill="#333"/>',
        f'<text x="{origin_x - 7}" y="{origin_y + 24}">0</text>',
    ]
    t = 270.0
    for cycle in range(4):
        x, y = t * c * c, t * c * s
        parts.append(
            f'<path d="M {point(t, 0)} L {point(x, y)} L {point(x, 0)}" '
            'class="step" marker-mid="url(#arrow)" marker-end="url(#arrow)"/>'
        )
        t = x
    parts.extend([
        f'<circle cx="{origin_x + 270}" cy="{origin_y}" r="4" fill="#2a6580"/>',
        f'<text x="{origin_x + 270}" y="{origin_y + 24}" text-anchor="middle">start</text>',
        f'<circle cx="{origin_x + t:.3f}" cy="{origin_y}" r="5" fill="#a34e35"/>',
        f'<text x="{offset + 210}" y="330" text-anchor="middle">After 4 cycles: {100 * c**8:.1f}% of initial distance</text>',
    ])
    return "\n".join(parts)


svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="355" viewBox="0 0 840 355" role="img" aria-labelledby="title desc">
<title id="title">Alternating projections between two lines</title>
<desc id="desc">Four cycles of orthogonal projection from the horizontal line B onto line A and back. A 35 degree angle reduces the initial distance much faster than a 15 degree angle.</desc>
<rect width="840" height="355" fill="#fff"/>
<style>text { font-family: Georgia, serif; font-size: 17px; fill: #333; } .heading { font-size: 21px; } .constraint { fill: none; stroke: #8d969b; stroke-width: 1.6; } .step { fill: none; stroke: #2a6580; stroke-width: 1.7; }</style>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#2a6580"/></marker></defs>
'''
svg += panel(0, 35) + "\n" + panel(420, 15) + "\n</svg>\n"
Path(__file__).with_name("alternating-projections-lines.svg").write_text(svg)
