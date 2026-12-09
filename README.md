# 3DPrintingCADPE — The "Pro Enough" Guide to 3D Printing & CAD

A friendly, zero-gatekeeping, deeply practical guide to parametric CAD, Design for Additive Manufacturing (DfAM), high-speed FDM and MSLA resin printing, multi-toolhead economics, and diagnosing real-world print failures.

## Files in This Repository

- **[`pro-enough-3d-printing-cad-guide.md`](pro-enough-3d-printing-cad-guide.md)** — Full Markdown source (34 sections across 6 parts, 4 appendices, 7 custom SVG figures, 7 Mermaid diagrams, and 16 hands-on Try It Yourself exercises).
- **[`pro-enough-3d-printing-cad-guide.html`](pro-enough-3d-printing-cad-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures and diagrams inlined).
- **[`pro-enough-3d-printing-cad-guide.pdf`](pro-enough-3d-printing-cad-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/`](code/)** — Runnable pure-Python verification lab ([`print_calc.py`](code/print_calc.py)) checking wall-width multiples, volumetric flow speed caps, M3/M4 heat-set boss geometry, resin hollowing savings, and single-nozzle AMS vs. multi-toolhead (Snapmaker U1 / Bambu Lab H3C) vs. Formlabs Form Studio 1 batch economics, plus the complete parametric OpenSCAD model ([`desk_dock.scad`](code/desk_dock.scad)) for Part 5.

## What's Inside

1. **Part 1: Foundations — How 3D Printing Actually Works (§1–§5)** — Why CAD + 3D printing together unlock rapid prototyping, 90-second history (1984 SLA through 2026 multi-toolheads and desktop MSLA), FDM vs. MSLA/LFD resin (plus SLS/MJF), motion kinematics (bed-slingers, CoreXY, Deltas, IDEX & toolchangers), safety first (VOCs/UFPs, UL GREENGUARD Gold resin air quality, nitrile gloves, IPA flammability, zero-drain resin disposal, and the food-safety reality), and an honest starter bench toolkit.
2. **Part 2: Parametric CAD — Designing Parts You Can Change Later (§6–§11)** — Polygon meshes vs. solid B-Rep CAD, picking a CAD tool in 2026 (FreeCAD 26.3, Autodesk Fusion Personal, Onshape Free, OpenSCAD, Shapr3D, SolidWorks for Makers), the Sketch-Constrain-Feature mental model and design intent, the 8 core 3D operations, master parameter tables, and multi-part assemblies plus clean `.STEP` and `.3MF` exports.
3. **Part 3: Designing for Print (DfAM) — Making Models That Survive Reality (§12–§17)** — Nozzle-width wall multiples and resin wall minimums, radial clearances (press, snug, loose/print-in-place) and 45° teardrop holes, layer-line anisotropy and orientation, the 45° overhang rule, bridging, and bed-side chamfers vs. fillets, mechanical joinery (M3/M4 brass heat-set inserts, captive hex nuts, cantilever snap-fits, dovetails), and resin DfAM (hollowing savings, 25°–45° tilt, drain/vent holes, and killing suction cups).
4. **Part 4: Slicing, Materials & Multicolor Systems (§18–§24)** — Inside modern slicers (OrcaSlicer, PrusaSlicer, Bambu Studio, Snapmaker Orca, Formlabs PreForm), walls vs. Gyroid infill and volumetric flow math ($v_{\max} = Q_{\max} / (h \cdot w)$), Input Shaping, Pressure Advance, tree supports, scarf seams, and PEI care, complete FDM filament & drying physics and MSLA resin field guides, multicolor purge-waste math and zero-gap PLA/PETG support interfaces, and an honest late-2026 comparison of the **Big Four Ecosystems**: **Formlabs** (Form Studio 1, Form 4/4L, Fuse 1+ 30W), **Bambu Lab** (A1, P2S, X2D, H2D, H3C SwapTek™ + AMS 3H, plus LAN-Only + Developer Mode), **Prusa Research** (MK4S, CORE One+ / L+, XL+, MMU3), and **Snapmaker** (U1 SnapSwap™, J1s, Artisan).
5. **Part 5: Running Project — The Modular Benchtop Sensor Enclosure & Desk Cable Dock (§25–§30)** — Six hands-on chapters taking one functional two-part enclosure + 3-channel cable dock from digital calipers through parametric CAD (`code/desk_dock.scad` + FreeCAD/Fusion feature tree), DfAM hardening, dual FDM + Formlabs MSLA slicing, a 12-minute corner tolerance coupon and M3 heat-set installation, and a quantitative 1-copy vs. 6-copy cost, time, and waste scorecard (`code/print_calc.py`).
6. **Part 6: Real-World Workflows & Troubleshooting Playbook (§31–§34)** — Two-stage IPA washing, drying before UV post-cure, warm-water support removal, wet sanding/priming, preventive maintenance and cold pulls, small-batch print farms vs. outsourcing SLS/MJF/CNC (PCBWay, JLCPCB, Craftcloud, Xometry), and a symptom-driven **"My Print Failed, Now What?"** troubleshooting playbook.
7. **Appendices A–D** — The 3D Printing & CAD Cheat Sheet, complete A–Z Glossary, Where to Learn More, and Worked Answers to all 16 Try It Yourself Exercises.

## Build

Verify the quantitative calculations, regenerate the SVG figures, and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 code/print_calc.py
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-3d-printing-cad-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-3d-printing-cad-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
