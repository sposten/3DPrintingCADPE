#!/usr/bin/env python3
"""Generate 7 clean, print-ready SVG figures for:
The "Pro Enough" Guide to 3D Printing & CAD.

Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_BG = "#eff6ff"
GREEN = "#16a34a"
GREEN_BG = "#f0fdf4"
RED = "#dc2626"
RED_BG = "#fef2f2"
AMBER = "#d97706"
AMBER_BG = "#fffbeb"
PURPLE = "#7c3aed"
PURPLE_BG = "#f5f3ff"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .mono {{ font-family: {MONO}; }}\n"
        f"      .title {{ font-size: 14.5px; font-weight: 700; fill: {INK}; }}\n"
        f"      .subtitle {{ font-size: 11px; fill: {SLATE}; }}\n"
        f"      .sub {{ font-size: 11.5px; font-weight: 700; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11px; font-weight: 700; fill: {INK}; }}\n"
        f"      .body {{ font-size: 10.5px; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 9.8px; fill: {SLATE}; }}\n"
        f"      .hdr {{ font-size: 10.5px; font-weight: 700; fill: #ffffff; }}\n"
        f"    </style>\n"
        f'    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{GREEN}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{AMBER}"/>\n'
        f"    </marker>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" stroke="{BORDER}" stroke-width="1" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def add_lines(
    parts: list[str],
    x: float,
    y: float,
    lines: list[str],
    cls: str = "sm",
    line_h: float = 14.5,
    anchor: str = "start",
    fill: str | None = None,
    weight: str | None = None,
) -> None:
    for i, line in enumerate(lines):
        attrs = f'x="{x}" y="{y + i * line_h}" class="{cls}" text-anchor="{anchor}"'
        if fill:
            attrs += f' fill="{fill}"'
        if weight:
            attrs += f' font-weight="{weight}"'
        parts.append(f"  <text {attrs}>{escape(line)}</text>")


def header_band(parts: list[str], title: str, subtitle: str) -> None:
    parts.append(f'  <text x="20" y="26" class="title">{escape(title)}</text>')
    parts.append(f'  <text x="20" y="42" class="subtitle">{escape(subtitle)}</text>')
    parts.append(f'  <line x1="20" y1="50" x2="700" y2="50" stroke="{BORDER}" stroke-width="1"/>')


def panel(
    parts: list[str],
    x: int,
    y: int,
    w: int,
    h: int,
    header: str,
    accent: str,
    bg: str,
    header_h: int = 24,
) -> None:
    parts.append(f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{bg}" stroke="{accent}" stroke-width="1.4"/>')
    parts.append(f'  <rect x="{x}" y="{y}" width="{w}" height="{header_h}" rx="6" fill="{accent}"/>')
    parts.append(f'  <rect x="{x}" y="{y + header_h - 5}" width="{w}" height="5" fill="{accent}"/>')
    parts.append(f'  <text x="{x + 10}" y="{y + 16}" class="hdr">{escape(header)}</text>')


# ---------------------------------------------------------------------------
# Figure 1: FDM vs. MSLA / LFD Resin Mechanics
# ---------------------------------------------------------------------------
def make_fig01() -> str:
    w, h = 720, 355
    p: list[str] = []
    header_band(
        p,
        "Figure 1: How FDM and MSLA (Resin) 3D Printers Build Parts",
        "FDM stacks melted plastic lines from the bottom up; MSLA cures liquid photopolymer upside down with UV light.",
    )

    # Left Panel: FDM
    panel(p, 20, 62, 330, 276, "FDM (Fused Deposition Modeling)", BLUE, BLUE_BG)
    # Schematic box inside left panel
    p.append(f'  <rect x="32" y="96" width="306" height="172" rx="5" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')

    # Spool
    p.append(f'  <circle cx="74" cy="134" r="22" fill="#e2e8f0" stroke="{SLATE}" stroke-width="2"/>')
    p.append(f'  <circle cx="74" cy="134" r="8" fill="#ffffff" stroke="{SLATE}" stroke-width="1.5"/>')
    p.append(f'  <text x="74" y="168" class="sm" text-anchor="middle">Filament Spool</text>')
    # Filament path
    p.append(f'  <path d="M 96 128 C 138 110, 172 104, 184 126" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    # Extruder + Hotend
    p.append(f'  <rect x="166" y="126" width="36" height="24" rx="3" fill="#dbeafe" stroke="{BLUE}" stroke-width="1.4"/>')
    p.append(f'  <text x="184" y="142" class="sm" text-anchor="middle" fill="{INK}">Drive</text>')
    p.append(f'  <rect x="172" y="150" width="24" height="24" rx="2" fill="#fee2e2" stroke="{RED}" stroke-width="1.4"/>')
    p.append(f'  <polygon points="178,174 190,174 184,188" fill="{AMBER}" stroke="{INK}" stroke-width="1.2"/>')
    # Labels for hotend
    p.append(f'  <line x1="202" y1="162" x2="218" y2="156" stroke="{SLATE}" stroke-width="1"/>')
    p.append(f'  <text x="222" y="154" class="lbl" fill="{RED}">Hotend (200-350 C)</text>')
    p.append(f'  <text x="222" y="167" class="sm">0.4 mm nozzle</text>')
    # Printed part layers
    for i in range(6):
        ly = 232 - i * 7
        p.append(f'  <rect x="136" y="{ly}" width="96" height="6" rx="2" fill="#93c5fd" stroke="{BLUE}" stroke-width="0.9"/>')
    p.append(f'  <text x="242" y="218" class="sm">Stacked plastic</text>')
    p.append(f'  <text x="242" y="230" class="sm">layers (0.1-0.3 mm)</text>')
    # Heated build plate
    p.append(f'  <rect x="88" y="240" width="192" height="11" rx="2" fill="#334155"/>')
    p.append(f'  <text x="184" y="262" class="lbl" text-anchor="middle">Heated Build Plate (PEI, 60-110 C)</text>')
    # Summary bullets
    add_lines(
        p,
        34,
        286,
        [
            "- Mechanical strength, large parts, low filament cost (~$20/kg)",
            "- Easy multicolor / multi-material (AMS or multi-toolhead)",
            "- Visible horizontal layer lines; anisotropic along Z-axis",
        ],
        cls="sm",
        line_h=15.5,
        fill=INK,
    )

    # Right Panel: MSLA / LFD Resin
    panel(p, 370, 62, 330, 276, "MSLA / LFD Resin (Stereolithography)", PURPLE, PURPLE_BG)
    p.append(f'  <rect x="382" y="96" width="306" height="172" rx="5" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')

    # Z-axis screw + upward arrow
    p.append(f'  <rect x="526" y="102" width="16" height="24" fill="#cbd5e1" stroke="{SLATE}" stroke-width="1"/>')
    p.append(f'  <line x1="564" y1="132" x2="564" y2="106" stroke="{GREEN}" stroke-width="2" marker-end="url(#arrowGreen)"/>')
    p.append(f'  <text x="574" y="122" class="lbl" fill="{GREEN}">Lifts Up (Z)</text>')
    # Inverted build plate
    p.append(f'  <rect x="468" y="126" width="132" height="10" rx="2" fill="#334155"/>')
    p.append(f'  <text x="412" y="134" class="sm">Build Plate</text>')
    # Supports + inverted cured part hanging down
    for sx in (494, 514, 534, 554, 574):
        p.append(f'  <line x1="{sx}" y1="136" x2="{sx}" y2="152" stroke="{SLATE}" stroke-width="1.3"/>')
    p.append(f'  <polygon points="486,152 582,152 572,190 496,190" fill="#c4b5fd" stroke="{PURPLE}" stroke-width="1.4"/>')
    p.append(f'  <text x="534" y="175" class="lbl" text-anchor="middle" fill="{INK}">Cured Part</text>')
    # Resin vat + liquid
    p.append(f'  <rect x="448" y="176" width="172" height="32" fill="#ddd6fe" fill-opacity="0.45" stroke="{SLATE}" stroke-width="1.5"/>')
    p.append(f'  <text x="626" y="192" class="sm">Liquid</text>')
    p.append(f'  <text x="626" y="204" class="sm">Resin Vat</text>')
    # Release film + LCD Mask
    p.append(f'  <rect x="448" y="208" width="172" height="6" fill="#94a3b8"/>')
    p.append(f'  <rect x="448" y="216" width="172" height="10" fill="#1e293b"/>')
    p.append(f'  <text x="440" y="224" class="sm" text-anchor="end">LCD Mask</text>')
    # UV LED rays
    for ux in (474, 504, 534, 564, 594):
        p.append(f'  <line x1="{ux}" y1="246" x2="{ux}" y2="229" stroke="{PURPLE}" stroke-width="1.6" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <rect x="454" y="246" width="160" height="14" rx="3" fill="#ede9fe" stroke="{PURPLE}" stroke-width="1.2"/>')
    p.append(f'  <text x="534" y="256" class="lbl" text-anchor="middle" fill="{PURPLE}">405 nm UV LED Array (LFD)</text>')

    add_lines(
        p,
        384,
        286,
        [
            "- Razor-sharp 35-50 um XY detail; smooth, near-isotropic finish",
            "- Full build plate cures in the same time as a single part",
            "- Requires nitrile gloves, ventilation, IPA wash & UV post-cure",
        ],
        cls="sm",
        line_h=15.5,
        fill=INK,
    )

    return svg_wrap(w, h, "\n".join(p))


# ---------------------------------------------------------------------------
# Figure 2: Layer-Line Anisotropy & Part Orientation
# ---------------------------------------------------------------------------
def make_fig02() -> str:
    w, h = 720, 330
    p: list[str] = []
    header_band(
        p,
        "Figure 2: Layer-Line Anisotropy — Orientation Decides Whether a Bracket Snaps",
        "FDM prints are strong along continuous XY strands and weakest when bending pulls horizontal Z-layers apart.",
    )

    configs = [
        (
            20,
            "1. Printed Upright (WEAK)",
            RED,
            RED_BG,
            "Delaminates at inner corner",
            "~40-60% of XY strength",
            "upright",
        ),
        (
            253,
            "2. Printed Flat (MIXED)",
            AMBER,
            AMBER_BG,
            "Base is strong; upright tab snaps",
            "Weak plane at base of vertical wall",
            "flat",
        ),
        (
            486,
            "3. Printed On Side (STRONGEST)",
            GREEN,
            GREEN_BG,
            "Continuous strands wrap 90 deg",
            "100% baseline bending strength",
            "side",
        ),
    ]

    for x, hdr, accent, bg, line1, line2, mode in configs:
        panel(p, x, 62, 214, 250, hdr, accent, bg)
        # Inner drawing canvas
        p.append(f'  <rect x="{x + 12}" y="96" width="190" height="148" rx="5" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
        # Build plate line
        p.append(f'  <line x1="{x + 24}" y1="226" x2="{x + 190}" y2="226" stroke="#334155" stroke-width="3"/>')
        p.append(f'  <text x="{x + 107}" y="239" class="sm" text-anchor="middle">Build Plate (XY Plane)</text>')

        if mode == "upright":
            # Tall L-bracket standing with top overhang arm
            pts = f"{x+58},224 {x+86},224 {x+86},146 {x+158},146 {x+158},120 {x+58},120"
            p.append(f'  <polygon points="{pts}" fill="#fee2e2" stroke="{RED}" stroke-width="1.6"/>')
            # Horizontal layer lines
            for ly in range(126, 224, 8):
                rx = x + 157 if ly < 146 else x + 85
                p.append(f'  <line x1="{x+59}" y1="{ly}" x2="{rx}" y2="{ly}" stroke="{RED}" stroke-width="0.7" stroke-opacity="0.6"/>')
            # Load arrow pulling down on arm
            p.append(f'  <line x1="{x+148}" y1="154" x2="{x+148}" y2="188" stroke="{INK}" stroke-width="2" marker-end="url(#arrowRed)"/>')
            p.append(f'  <text x="{x+156}" y="176" class="lbl" fill="{RED}">Load F</text>')
            # Snap line at corner
            p.append(f'  <line x1="{x+54}" y1="146" x2="{x+94}" y2="146" stroke="{RED}" stroke-width="2.2" stroke-dasharray="4,2"/>')
            p.append(f'  <text x="{x+100}" y="198" class="sm" fill="{RED}" font-weight="700">Crack splits layers!</text>')
        elif mode == "flat":
            # L-bracket sitting with flat foot on plate and vertical wall going up
            pts = f"{x+52},224 {x+164},224 {x+164},198 {x+80},198 {x+80},122 {x+52},122"
            p.append(f'  <polygon points="{pts}" fill="#fef3c7" stroke="{AMBER}" stroke-width="1.6"/>')
            for ly in range(128, 224, 8):
                rx = x + 163 if ly >= 198 else x + 79
                p.append(f'  <line x1="{x+53}" y1="{ly}" x2="{rx}" y2="{ly}" stroke="{AMBER}" stroke-width="0.7" stroke-opacity="0.65"/>')
            # Side load arrow on vertical tab
            p.append(f'  <line x1="{x+122}" y1="136" x2="{x+86}" y2="136" stroke="{INK}" stroke-width="2" marker-end="url(#arrowAmber)"/>')
            p.append(f'  <text x="{x+126}" y="140" class="lbl" fill="{AMBER}">Load F</text>')
            # Weak plane line
            p.append(f'  <line x1="{x+46}" y1="198" x2="{x+88}" y2="198" stroke="{RED}" stroke-width="2" stroke-dasharray="4,2"/>')
            p.append(f'  <text x="{x+94}" y="182" class="sm" fill="{AMBER}" font-weight="700">Shears at base weld</text>')
        else:
            # L-bracket lying on its side: viewed from above/angle showing continuous L-shaped contour paths
            pts = f"{x+52},216 {x+164},216 {x+164},186 {x+82},186 {x+82},116 {x+52},116"
            p.append(f'  <polygon points="{pts}" fill="#dcfce7" stroke="{GREEN}" stroke-width="1.6"/>')
            # Continuous L-shaped filament loops inside
            for inset in (6, 12, 18):
                lx1, ly1 = x + 52 + inset, 116 + inset
                lx2, ly2 = x + 164 - inset, 216 - inset
                inner_x = x + 82 - inset / 2
                inner_y = 186 + inset / 2
                p.append(
                    f'  <polyline points="{lx1},{ly1} {lx1},{ly2} {lx2},{ly2}" '
                    f'fill="none" stroke="{GREEN}" stroke-width="1.2" stroke-opacity="0.75"/>'
                )
            p.append(f'  <line x1="{x+124}" y1="132" x2="{x+88}" y2="132" stroke="{INK}" stroke-width="2" marker-end="url(#arrowGreen)"/>')
            p.append(f'  <text x="{x+128}" y="136" class="lbl" fill="{GREEN}">Load F</text>')
            p.append(f'  <text x="{x+94}" y="168" class="sm" fill="{GREEN}" font-weight="700">Continuous XY fibers</text>')

        add_lines(p, x + 107, 268, [line1, line2], cls="body", line_h=16, anchor="middle", fill=INK)
        p.append(f'  <text x="{x + 107}" y="302" class="sm" text-anchor="middle" fill="{accent}" font-weight="700">{"Avoid for structural loads" if mode=="upright" else ("OK only if tab is unloaded" if mode=="flat" else "Pro Enough Best Practice")}</text>')

    return svg_wrap(w, h, "\n".join(p))


# ---------------------------------------------------------------------------
# Figure 3: Tolerance & Clearance Chart + Teardrop Holes
# ---------------------------------------------------------------------------
def make_fig03() -> str:
    w, h = 720, 345
    p: list[str] = []
    header_band(
        p,
        "Figure 3: Designing Fits & Clearances (And Fixing Undersized Horizontal Holes)",
        "Never model a 10.0 mm peg for a 10.0 mm hole — add radial clearance for your printer's real-world tolerance.",
    )

    # Top Section: Clearance Bar
    p.append(f'  <text x="20" y="72" class="sub">Radial Clearance Between Mating Parts (Standard 0.4 mm FDM Nozzle)</text>')
    bar_x, bar_y, bar_w, bar_h = 24, 84, 672, 42
    # 0.00 to 0.55 mm mapped across 672 px
    bands = [
        (0.00, 0.10, RED, RED_BG, "Fused / Jammed", "0.00-0.10 mm"),
        (0.10, 0.18, AMBER, AMBER_BG, "Press Fit", "0.10-0.15 mm"),
        (0.18, 0.34, BLUE, BLUE_BG, "Snug Sliding (Lids, Dowels)", "0.20-0.30 mm"),
        (0.34, 0.55, GREEN, GREEN_BG, "Free Hinge / Print-in-Place", "0.40-0.50 mm"),
    ]
    for a, b, acc, bg, lbl, rng in bands:
        x1 = bar_x + (a / 0.55) * bar_w
        bw = ((b - a) / 0.55) * bar_w
        p.append(f'  <rect x="{x1:.1f}" y="{bar_y}" width="{bw:.1f}" height="{bar_h}" fill="{bg}" stroke="{acc}" stroke-width="1.4"/>')
        cx = x1 + bw / 2
        p.append(f'  <text x="{cx:.1f}" y="{bar_y + 18}" class="lbl" text-anchor="middle" fill="{acc}">{escape(lbl)}</text>')
        p.append(f'  <text x="{cx:.1f}" y="{bar_y + 33}" class="sm" text-anchor="middle" fill="{INK}">{escape(rng)}</text>')

    # Ticks below bar
    for val in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5):
        tx = bar_x + (val / 0.55) * bar_w
        p.append(f'  <line x1="{tx:.1f}" y1="{bar_y + bar_h}" x2="{tx:.1f}" y2="{bar_y + bar_h + 6}" stroke="{SLATE}" stroke-width="1.2"/>')
        p.append(f'  <text x="{tx:.1f}" y="{bar_y + bar_h + 18}" class="sm" text-anchor="middle">{val:.1f} mm</text>')

    # Bottom Left: Why horizontal holes print small
    panel(p, 20, 162, 330, 166, "Problem: Round Horizontal Holes Print Small & Oval", RED, RED_BG)
    p.append(f'  <rect x="34" y="196" width="114" height="118" rx="4" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    # Nominal circle dashed
    p.append(f'  <circle cx="91" cy="255" r="34" fill="none" stroke="{SLATE}" stroke-width="1.3" stroke-dasharray="4,3"/>')
    # Drooped actual printed hole
    p.append(f'  <path d="M 60 255 A 31 31 0 1 0 122 255 C 122 237, 108 232, 91 232 C 74 232, 60 237, 60 255 Z" fill="#fee2e2" stroke="{RED}" stroke-width="1.8"/>')
    p.append(f'  <text x="91" y="258" class="sm" text-anchor="middle" fill="{RED}" font-weight="700">Drooped roof</text>')
    p.append(f'  <text x="91" y="302" class="sm" text-anchor="middle">Dashed=CAD</text>')
    p.append(f'  <text x="91" y="312" class="sm" text-anchor="middle">Red=Printed</text>')
    add_lines(
        p,
        158,
        212,
        [
            "Three causes shrink holes:",
            "1. Top of a horizontal hole is a",
            "   nearly flat overhang -> sags.",
            "2. Curved walls pull inward as",
            "   hot filament cools.",
            "3. STL chords cut inside circles.",
            "Result: 0.15-0.35 mm undersized.",
        ],
        cls="sm",
        line_h=14.5,
        fill=INK,
    )

    # Bottom Right: Teardrop Fix
    panel(p, 370, 162, 330, 166, "Fix: 45-Degree Teardrop Hole (Self-Supporting)", GREEN, GREEN_BG)
    p.append(f'  <rect x="384" y="196" width="114" height="118" rx="4" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    # Teardrop geometry
    cx, cy, r = 441, 262, 30
    p.append(
        f'  <path d="M {cx - 21.2:.1f} {cy - 21.2:.1f} L {cx} {cy - 42.4:.1f} L {cx + 21.2:.1f} {cy - 21.2:.1f} '
        f'A {r} {r} 0 1 1 {cx - 21.2:.1f} {cy - 21.2:.1f} Z" fill="#dcfce7" stroke="{GREEN}" stroke-width="1.8"/>'
    )
    p.append(f'  <circle cx="{cx}" cy="{cy}" r="{r - 4}" fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="3,2"/>')
    p.append(f'  <text x="{cx}" y="{cy + 4}" class="sm" text-anchor="middle" fill="{BLUE}" font-weight="700">Shaft Fits!</text>')
    p.append(f'  <text x="{cx}" y="213" class="sm" text-anchor="middle" fill="{GREEN}" font-weight="700">45 deg peak</text>')
    add_lines(
        p,
        508,
        212,
        [
            "Why engineers love teardrops:",
            "- Replaces the flat 12-o'clock",
            "  roof with two clean 45 deg",
            "  slopes (zero supports needed).",
            "- Keeps true bearing/bolt ID.",
            "- Bonus: For vertical M3 holes,",
            "  print a 12-min test coupon!",
        ],
        cls="sm",
        line_h=14.5,
        fill=INK,
    )

    return svg_wrap(w, h, "\n".join(p))


# ---------------------------------------------------------------------------
# Figure 4: 45-Degree Overhang Rule & Bed-Side Chamfer vs. Fillet
# ---------------------------------------------------------------------------
def make_fig04() -> str:
    w, h = 720, 330
    p: list[str] = []
    header_band(
        p,
        "Figure 4: The 45-Degree Overhang Rule & Why Chamfers Beat Fillets on the Bed",
        "Each FDM layer needs solid plastic underneath it; curved bed-side fillets begin as near-horizontal overhangs.",
    )

    # Left Panel: Overhang Fan
    panel(p, 20, 62, 232, 250, "The 45-Degree Overhang Rule", BLUE, BLUE_BG)
    p.append(f'  <rect x="32" y="96" width="208" height="202" rx="5" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    # Vertical base pillar
    ox, oy = 56, 266
    p.append(f'  <line x1="40" y1="{oy}" x2="228" y2="{oy}" stroke="#334155" stroke-width="3"/>')
    p.append(f'  <rect x="{ox - 10}" y="114" width="10" height="{oy - 114}" fill="#cbd5e1" stroke="{SLATE}" stroke-width="1"/>')
    # Rays from (ox, oy) upward at 30, 45, 60, 75 deg from vertical
    import math
    rays = [
        (30, GREEN, "30 deg: Crisp"),
        (45, BLUE, "45 deg: Safe limit"),
        (60, AMBER, "60 deg: Rough"),
        (75, RED, "75 deg: Support"),
    ]
    for deg, col, lbl in rays:
        rad = math.radians(deg)
        length = 126 if deg == 30 else (106 if deg == 45 else (98 if deg == 60 else 84))
        ex = ox + length * math.sin(rad)
        ey = oy - length * math.cos(rad)
        p.append(f'  <line x1="{ox}" y1="{oy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="2.4"/>')
        p.append(f'  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.5" fill="{col}"/>')
        tx, ty = ex + 6, ey + 3
        p.append(f'  <text x="{tx:.1f}" y="{ty:.1f}" class="sm" fill="{col}" font-weight="700">{escape(lbl)}</text>')
    p.append(f'  <text x="136" y="286" class="sm" text-anchor="middle">Angle measured from vertical</text>')

    # Right Panel: Bed-Side Fillet vs Chamfer
    panel(p, 268, 62, 432, 250, "Bottom Edge Sitting on the Build Plate (Z = 0)", SLATE, LIGHT_BG)

    # Sub-box A: Fillet (Bad)
    p.append(f'  <rect x="282" y="96" width="196" height="202" rx="5" fill="{RED_BG}" stroke="{RED}" stroke-width="1.3"/>')
    p.append(f'  <text x="380" y="114" class="lbl" text-anchor="middle" fill="{RED}">Avoid: Bed-Side Fillet</text>')
    # Build plate
    p.append(f'  <line x1="296" y1="220" x2="464" y2="220" stroke="#334155" stroke-width="3"/>')
    # Part profile with steep curved fillet at bottom-left
    p.append(f'  <path d="M 358 219 Q 312 219 312 173 L 312 132 L 448 132 L 448 219 Z" fill="#ffffff" stroke="{RED}" stroke-width="2"/>')
    # Layer staircase showing overhang curl
    for i in range(5):
        ly = 213 - i * 8
        p.append(f'  <line x1="{346 - i * 8}" y1="{ly}" x2="447" y2="{ly}" stroke="{RED}" stroke-width="0.7" stroke-opacity="0.5"/>')
    # Callout pointing to tangent near bottom
    p.append(f'  <line x1="322" y1="215" x2="332" y2="231" stroke="{RED}" stroke-width="1.3"/>')
    add_lines(
        p,
        380,
        244,
        [
            "Starts at ~80 deg overhang!",
            "Bottom 3-4 layers droop, curl,",
            "and leave a rough, scarred rim.",
        ],
        cls="sm",
        line_h=14,
        anchor="middle",
        fill=INK,
    )

    # Sub-box B: 45-deg Chamfer (Good)
    p.append(f'  <rect x="490" y="96" width="196" height="202" rx="5" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.3"/>')
    p.append(f'  <text x="588" y="114" class="lbl" text-anchor="middle" fill="{GREEN}">Best: 45-Deg Bed Chamfer</text>')
    p.append(f'  <line x1="504" y1="220" x2="672" y2="220" stroke="#334155" stroke-width="3"/>')
    # Part profile with crisp 45 deg chamfer at bottom-left
    p.append(f'  <polygon points="562,219 520,177 520,132 656,132 656,219" fill="#ffffff" stroke="{GREEN}" stroke-width="2"/>')
    for i in range(5):
        ly = 213 - i * 8
        lx = 556 - i * 8
        p.append(f'  <line x1="{lx}" y1="{ly}" x2="655" y2="{ly}" stroke="{GREEN}" stroke-width="0.7" stroke-opacity="0.5"/>')
    p.append(f'  <text x="518" y="210" class="sm" fill="{GREEN}" font-weight="700">45 deg</text>')
    add_lines(
        p,
        588,
        244,
        [
            "Constant 45 deg overhang.",
            "Prints crisp with zero supports",
            "and eliminates elephant's foot!",
        ],
        cls="sm",
        line_h=14,
        anchor="middle",
        fill=INK,
    )

    return svg_wrap(w, h, "\n".join(p))


# ---------------------------------------------------------------------------
# Figure 5: Walls vs. Infill Cross-Section
# ---------------------------------------------------------------------------
def make_fig05() -> str:
    w, h = 720, 325
    p: list[str] = []
    header_band(
        p,
        "Figure 5: Why More Walls Beat High Infill Density (Cross-Section View)",
        "Bending and impact stresses peak at the outer skin; extra perimeters add far more strength per gram than dense infill.",
    )

    # Left: 2 walls + 50% grid infill
    panel(p, 20, 62, 330, 214, "Weaker & Heavier: 2 Walls (0.84 mm) + 50% Grid", AMBER, AMBER_BG)
    # Outer square
    bx, by, bs = 40, 102, 130
    p.append(f'  <rect x="{bx}" y="{by}" width="{bs}" height="{bs}" rx="6" fill="#fef3c7" stroke="{AMBER}" stroke-width="4"/>')
    p.append(f'  <rect x="{bx+6}" y="{by+6}" width="{bs-12}" height="{bs-12}" rx="3" fill="#ffffff" stroke="{AMBER}" stroke-width="1.5"/>')
    # Dense 50% grid lines inside
    for step in range(16, bs - 8, 12):
        p.append(f'  <line x1="{bx+6}" y1="{by+step}" x2="{bx+bs-6}" y2="{by+step}" stroke="{AMBER}" stroke-width="1.1"/>')
        p.append(f'  <line x1="{bx+step}" y1="{by+6}" x2="{bx+step}" y2="{by+bs-6}" stroke="{AMBER}" stroke-width="1.1"/>')
    add_lines(
        p,
        184,
        118,
        [
            "Thin 0.84 mm outer shell",
            "- Cracks easily on drops",
            "- Screws strip right out",
            "- Grid crossings scrape",
            "  the nozzle at high speed",
            "- Wastes filament near",
            "  low-stress neutral axis",
        ],
        cls="sm",
        line_h=16,
        fill=INK,
    )

    # Right: 4 walls + 15% gyroid infill
    panel(p, 370, 62, 330, 214, "Stronger & Faster: 4 Walls (1.68 mm) + 15% Gyroid", GREEN, GREEN_BG)
    gx, gy, gs = 390, 102, 130
    p.append(f'  <rect x="{gx}" y="{gy}" width="{gs}" height="{gs}" rx="6" fill="#bbf7d0" stroke="{GREEN}" stroke-width="4"/>')
    for ins in (5, 10, 15):
        p.append(f'  <rect x="{gx+ins}" y="{gy+ins}" width="{gs-2*ins}" height="{gs-2*ins}" rx="3" fill="none" stroke="{GREEN}" stroke-width="1.8"/>')
    p.append(f'  <rect x="{gx+18}" y="{gy+18}" width="{gs-36}" height="{gs-36}" rx="2" fill="#ffffff" stroke="{GREEN}" stroke-width="1.2"/>')
    # Wavy 15% gyroid curves inside
    for row in (36, 62, 88):
        y0 = gy + row
        p.append(
            f'  <path d="M {gx+20} {y0} Q {gx+42} {y0-12}, {gx+65} {y0} T {gx+110} {y0}" '
            f'fill="none" stroke="{GREEN}" stroke-width="1.4" stroke-opacity="0.75"/>'
        )
    for col in (42, 74, 100):
        x0 = gx + col
        p.append(
            f'  <path d="M {x0} {gy+20} Q {x0+10} {gy+44}, {x0} {gy+65} T {x0} {gy+110}" '
            f'fill="none" stroke="{GREEN}" stroke-width="1.2" stroke-opacity="0.55"/>'
        )
    add_lines(
        p,
        534,
        118,
        [
            "Thick 1.68 mm outer shell",
            "- Carries peak bending",
            "  and torsion loads",
            "- Holds heat-set inserts",
            "- Gyroid never crosses",
            "  itself on the same layer",
            "- Equal strength in XYZ",
        ],
        cls="sm",
        line_h=16,
        fill=INK,
    )

    # Bottom Callout Banner
    p.append(f'  <rect x="20" y="286" width="680" height="28" rx="5" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.2"/>')
    p.append(
        f'  <text x="360" y="304" class="lbl" text-anchor="middle" fill="{BLUE}">'
        f'Pro Enough Rule: Use 3-4 walls (1.26-1.68 mm) and 15-20% Gyroid or Cubic infill for 90% of functional parts.'
        f"</text>"
    )

    return svg_wrap(w, h, "\n".join(p))


# ---------------------------------------------------------------------------
# Figure 6: Multicolor Architectures & Verified Purge Waste Comparison
# ---------------------------------------------------------------------------
def make_fig06() -> str:
    w, h = 720, 368
    p: list[str] = []
    header_band(
        p,
        "Figure 6: Multicolor Waste — Single-Nozzle AMS/MMU vs. Multi-Toolhead Changers",
        "Verified math for our 54 g Benchtop Sensor Enclosure (120 material swaps per build plate, from code/print_calc.py).",
    )

    # Top two architecture mini-cards
    panel(p, 20, 60, 330, 82, "Single-Nozzle Changer (AMS 2 Pro / MMU3)", RED, RED_BG, header_h=22)
    add_lines(
        p,
        32,
        98,
        [
            "Multiple spools merge into ONE hotend.",
            "Every color swap cuts, retracts, and purges ~0.45 g (~55 s).",
            "Best trick: fill the build plate to amortize fixed purge waste!",
        ],
        cls="sm",
        line_h=14,
        fill=INK,
    )

    panel(p, 370, 60, 330, 82, "Multi-Toolhead (Bambu H3C / Snapmaker U1 / Prusa XL+)", GREEN, GREEN_BG, header_h=22)
    add_lines(
        p,
        382,
        98,
        [
            "4 to 9 dedicated hotends dock & swap in 5-6 seconds.",
            "Zero nozzle flushing (8 g tiny wipe tower -> 87.5% less waste).",
            "Unlocks 75A TPU, soluble supports & mixed nozzle sizes!",
        ],
        cls="sm",
        line_h=14,
        fill=INK,
    )

    # Bar chart frame
    p.append(f'  <rect x="20" y="152" width="680" height="202" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <text x="34" y="172" class="sub">Filament Used per Enclosure Unit (Grams)</text>')

    # Legend
    p.append(f'  <rect x="416" y="162" width="12" height="10" rx="2" fill="{BLUE}"/>')
    p.append(f'  <text x="432" y="171" class="sm">Useful Part (54.0 g)</text>')
    p.append(f'  <rect x="556" y="162" width="12" height="10" rx="2" fill="{RED}"/>')
    p.append(f'  <text x="572" y="171" class="sm">Purge / Tower Waste</text>')

    # Exact values from code/print_calc.py
    rows = [
        ("Single-Nozzle AMS (1 copy)", 54.0, 64.0, "64.0 g waste (54.2%) | 3.42 h/u"),
        ("Single-Nozzle AMS (6 copies)", 54.0, 10.7, "10.7 g/u waste (16.5%) | 1.89 h/u"),
        ("Snapmaker U1 4-Head (1 copy)", 54.0, 8.0, "8.0 g waste (12.9%) | 1.75 h/u"),
        ("Bambu H3C 9-Head (1 copy)", 54.0, 8.0, "8.0 g waste (12.9%) | 1.53 h/u"),
        ("Multi-Toolhead (6 copies)", 54.0, 1.3, "1.3 g/u waste (2.4%) | 1.37-1.61 h/u"),
    ]

    bar_x0 = 216
    scale = 2.45  # 120 g -> 294 px (fits nicely up to x=510, leaving room for text up to x=690)
    y_start = 192
    row_h = 30

    for idx, (label, useful, waste, note) in enumerate(rows):
        ry = y_start + idx * row_h
        p.append(f'  <text x="{bar_x0 - 8}" y="{ry + 14}" class="body" text-anchor="end" font-weight="600">{escape(label)}</text>')
        uw = useful * scale
        ww = max(3.0, waste * scale)
        p.append(f'  <rect x="{bar_x0}" y="{ry + 2}" width="{uw:.1f}" height="18" rx="2" fill="{BLUE}"/>')
        p.append(f'  <rect x="{bar_x0 + uw:.1f}" y="{ry + 2}" width="{ww:.1f}" height="18" rx="2" fill="{RED}"/>')
        p.append(f'  <text x="{bar_x0 + uw / 2:.1f}" y="{ry + 14.5}" class="sm" text-anchor="middle" style="fill:#ffffff;font-weight:700">54 g</text>')
        p.append(f'  <text x="{bar_x0 + uw + ww + 8:.1f}" y="{ry + 14.5}" class="sm" fill="{INK}">{escape(note)}</text>')

    return svg_wrap(w, h, "\n".join(p))


# ---------------------------------------------------------------------------
# Figure 7: Resin Orientation, Suction Cups & Drain/Vent Holes
# ---------------------------------------------------------------------------
def make_fig07() -> str:
    w, h = 720, 340
    p: list[str] = []
    header_band(
        p,
        "Figure 7: Resin DfAM — Breaking Suction Cups with 30-Degree Tilt & Vent Holes",
        "Printing a hollow box flat traps vacuum against the release film; tilting plus drain/vent holes prevents blowouts.",
    )

    # Left: Suction Cup Trap
    panel(p, 20, 62, 330, 260, "FAIL: Flat Hollow Box (Sealed Suction Cup)", RED, RED_BG)
    p.append(f'  <rect x="34" y="96" width="302" height="156" rx="5" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    # Build plate at top
    p.append(f'  <rect x="78" y="108" width="214" height="10" rx="2" fill="#334155"/>')
    p.append(f'  <text x="185" y="105" class="sm" text-anchor="middle">Inverted Build Plate (Lifting Up)</text>')
    # Hollow box sealed straight down onto release film
    p.append(f'  <path d="M 112 118 L 258 118 L 258 214 L 240 214 L 240 134 L 130 134 L 130 214 L 112 214 Z" fill="#fecaca" stroke="{RED}" stroke-width="1.8"/>')
    # Trapped vacuum cavity label
    p.append(f'  <text x="185" y="168" class="lbl" text-anchor="middle" fill="{RED}">SEALED VACUUM</text>')
    p.append(f'  <text x="185" y="182" class="sm" text-anchor="middle" fill="{RED}">(Plunger Effect!)</text>')
    # Arrows pulling up vs stuck down
    p.append(f'  <line x1="88" y1="184" x2="88" y2="146" stroke="{RED}" stroke-width="2" marker-end="url(#arrowRed)"/>')
    p.append(f'  <text x="82" y="170" class="sm" text-anchor="end" fill="{RED}">High</text>')
    p.append(f'  <text x="82" y="181" class="sm" text-anchor="end" fill="{RED}">peel!</text>')
    # Release film
    p.append(f'  <rect x="64" y="216" width="242" height="8" rx="2" fill="#94a3b8"/>')
    p.append(f'  <text x="185" y="238" class="sm" text-anchor="middle">Vat Release Film (LFD / FEP)</text>')

    add_lines(
        p,
        36,
        270,
        [
            "- Massive peel force rips walls or tears parts off supports",
            "- Trapped liquid resin never drains or cures -> cracks later",
            "- Huge flat cross-section causes warping & blooming",
        ],
        cls="sm",
        line_h=15.5,
        fill=INK,
    )

    # Right: Tilted 30 deg + Vent/Drain Holes
    panel(p, 370, 62, 330, 260, "PASS: Tilted 30 Deg + Two 3.5 mm Vent/Drain Holes", GREEN, GREEN_BG)
    p.append(f'  <rect x="384" y="96" width="302" height="156" rx="5" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    # Build plate at top
    p.append(f'  <rect x="428" y="108" width="214" height="10" rx="2" fill="#334155"/>')
    p.append(f'  <text x="535" y="105" class="sm" text-anchor="middle">Build Plate (Small Peel Footprint)</text>')
    # Support struts
    for sx, sy in ((466, 152), (496, 134), (528, 128), (562, 146), (594, 166)):
        p.append(f'  <line x1="{sx}" y1="118" x2="{sx}" y2="{sy}" stroke="{SLATE}" stroke-width="1.3"/>')
    # Tilted hollow box rotated ~28 deg
    p.append('  <g transform="translate(532, 166) rotate(28)">')
    p.append(f'    <rect x="-64" y="-26" width="128" height="52" rx="3" fill="#bbf7d0" stroke="{GREEN}" stroke-width="1.8"/>')
    p.append(f'    <rect x="-52" y="-16" width="104" height="32" rx="2" fill="#ffffff" stroke="{GREEN}" stroke-width="1.2"/>')
    # Vent hole near highest (closest to build plate) corner
    p.append(f'    <rect x="-44" y="-29" width="14" height="16" fill="#ffffff" stroke="{BLUE}" stroke-width="1.4"/>')
    # Second drain hole at opposite low corner
    p.append(f'    <rect x="30" y="13" width="14" height="16" fill="#ffffff" stroke="{BLUE}" stroke-width="1.4"/>')
    p.append("  </g>")
    # Callout labels for vent & drain holes
    p.append(f'  <line x1="498" y1="126" x2="452" y2="148" stroke="{BLUE}" stroke-width="1.3"/>')
    p.append(f'  <text x="448" y="152" class="sm" text-anchor="end" fill="{BLUE}" font-weight="700">Vent hole</text>')
    p.append(f'  <text x="448" y="163" class="sm" text-anchor="end">(near plate)</text>')
    p.append(f'  <line x1="564" y1="202" x2="614" y2="202" stroke="{BLUE}" stroke-width="1.3"/>')
    p.append(f'  <text x="618" y="199" class="sm" fill="{BLUE}" font-weight="700">Drain hole</text>')
    p.append(f'  <text x="618" y="210" class="sm">(3.5 mm+)</text>')
    # Release film
    p.append(f'  <rect x="414" y="216" width="242" height="8" rx="2" fill="#94a3b8"/>')
    p.append(f'  <text x="535" y="238" class="sm" text-anchor="middle">Tiny cross-section peels smoothly off film</text>')

    add_lines(
        p,
        386,
        270,
        [
            "- Vent hole near build plate breaks vacuum on every layer",
            "- Opposite drain hole lets resin + IPA flush out cleanly",
            "- Keep shell walls >= 2.0 mm; hollowing saves 70%+ resin",
        ],
        cls="sm",
        line_h=15.5,
        fill=INK,
    )

    return svg_wrap(w, h, "\n".join(p))


def main() -> None:
    generators = {
        "fig01_fdm_vs_msla_mechanics.svg": make_fig01,
        "fig02_anisotropy_layer_strength.svg": make_fig02,
        "fig03_tolerance_clearance_chart.svg": make_fig03,
        "fig04_overhang_chamfer_vs_fillet.svg": make_fig04,
        "fig05_wall_infill_cross_section.svg": make_fig05,
        "fig06_multicolor_architectures_waste.svg": make_fig06,
        "fig07_resin_orientation_suction_cup.svg": make_fig07,
    }
    for filename, fn in generators.items():
        svg_text = fn()
        # Validate XML strictly before saving
        ET.fromstring(svg_text)
        dest = OUT / filename
        dest.write_text(svg_text, encoding="utf-8")
        print(f"Wrote & validated {dest.name} ({len(svg_text):,} bytes)")


if __name__ == "__main__":
    main()
