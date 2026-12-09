#!/usr/bin/env python3
"""Numerical verification lab for:
The "Pro Enough" Guide to 3D Printing & CAD.

Pure Python 3 standard library. Run directly to verify every quantitative
example, table, and exercise answer in the guide:

    python3 code/print_calc.py
"""
from __future__ import annotations

import math


def wall_thickness_table(nozzle_mm: float = 0.40, line_width_mm: float = 0.42) -> list[tuple[int, float]]:
    """Return (perimeter_count, total_wall_mm) for classic fixed-width perimeters."""
    return [(n, round(n * line_width_mm, 2)) for n in (1, 2, 3, 4, 5, 6)]


def max_print_speed_mm_s(max_flow_mm3_s: float, layer_height_mm: float, line_width_mm: float) -> float:
    """Volumetric flow cap: v_max = Q_max / (h * w)."""
    return max_flow_mm3_s / (layer_height_mm * line_width_mm)


def resin_hollow_savings(
    outer_l_mm: float,
    outer_w_mm: float,
    outer_h_mm: float,
    wall_mm: float,
    resin_price_per_l: float = 79.0,
) -> dict[str, float]:
    """Compare solid vs. hollowed rectangular block resin volume and cost."""
    solid_ml = (outer_l_mm * outer_w_mm * outer_h_mm) / 1000.0
    inner_l = max(0.0, outer_l_mm - 2.0 * wall_mm)
    inner_w = max(0.0, outer_w_mm - 2.0 * wall_mm)
    inner_h = max(0.0, outer_h_mm - 2.0 * wall_mm)
    cavity_ml = (inner_l * inner_w * inner_h) / 1000.0
    shell_ml = solid_ml - cavity_ml
    savings_pct = (cavity_ml / solid_ml) * 100.0 if solid_ml > 0 else 0.0
    return {
        "solid_ml": solid_ml,
        "shell_ml": shell_ml,
        "cavity_ml": cavity_ml,
        "savings_pct": savings_pct,
        "solid_cost": (solid_ml / 1000.0) * resin_price_per_l,
        "shell_cost": (shell_ml / 1000.0) * resin_price_per_l,
    }


def multicolor_fdm_scenario(
    copies: int,
    part_mass_g: float,
    swaps_per_plate: int,
    flush_per_swap_g: float,
    prime_tower_g: float,
    base_print_min_per_copy: float,
    swap_sec: float,
    filament_price_per_kg: float = 22.0,
    power_kw: float = 0.14,
    elec_price_per_kwh: float = 0.16,
) -> dict[str, float]:
    """Compute material, waste, time, and cost for an FDM multicolor plate."""
    useful_g = copies * part_mass_g
    waste_g = swaps_per_plate * flush_per_swap_g + prime_tower_g
    total_g = useful_g + waste_g
    waste_share_pct = (waste_g / total_g) * 100.0

    swap_min = (swaps_per_plate * swap_sec) / 60.0
    total_min = copies * base_print_min_per_copy + swap_min
    total_hr = total_min / 60.0

    mat_cost_total = (total_g / 1000.0) * filament_price_per_kg
    elec_cost_total = total_hr * power_kw * elec_price_per_kwh
    total_cost = mat_cost_total + elec_cost_total

    return {
        "copies": float(copies),
        "useful_g": useful_g,
        "waste_g": waste_g,
        "waste_per_unit_g": waste_g / copies,
        "total_g": total_g,
        "waste_share_pct": waste_share_pct,
        "swap_min": swap_min,
        "total_min": total_min,
        "total_hr": total_hr,
        "hr_per_unit": total_hr / copies,
        "mat_cost_per_unit": mat_cost_total / copies,
        "elec_cost_per_unit": elec_cost_total / copies,
        "cost_per_unit": total_cost / copies,
    }


def resin_msla_scenario(
    copies: int,
    max_per_plate: int,
    part_ml: float,
    supports_ml: float,
    z_height_mm: float,
    avg_speed_mm_hr: float = 40.0,
    post_process_min_per_plate: float = 35.0,
    resin_price_per_l: float = 79.0,
    consumables_per_unit: float = 0.45,
    power_kw: float = 0.12,
    elec_price_per_kwh: float = 0.16,
) -> dict[str, float]:
    """Compute time, resin volume, and cost for a Formlabs Form 4 MSLA batch."""
    plates = math.ceil(copies / max_per_plate)
    print_hr_per_plate = z_height_mm / avg_speed_mm_hr
    total_print_hr = plates * print_hr_per_plate
    total_post_hr = (plates * post_process_min_per_plate) / 60.0
    total_wall_hr = total_print_hr + total_post_hr

    total_ml_per_unit = part_ml + supports_ml
    resin_cost_per_unit = (total_ml_per_unit / 1000.0) * resin_price_per_l
    elec_cost_total = total_print_hr * power_kw * elec_price_per_kwh
    elec_cost_per_unit = elec_cost_total / copies
    total_cost_per_unit = resin_cost_per_unit + consumables_per_unit + elec_cost_per_unit

    return {
        "copies": float(copies),
        "plates": float(plates),
        "print_hr_total": total_print_hr,
        "print_hr_per_unit": total_print_hr / copies,
        "post_hr_total": total_post_hr,
        "total_wall_hr": total_wall_hr,
        "resin_ml_per_unit": total_ml_per_unit,
        "support_waste_pct": (supports_ml / total_ml_per_unit) * 100.0,
        "resin_cost_per_unit": resin_cost_per_unit,
        "elec_cost_per_unit": elec_cost_per_unit,
        "cost_per_unit": total_cost_per_unit,
    }


def main() -> None:
    print("=== 1. FDM WALL THICKNESS MULTIPLES (0.40 mm nozzle, 0.42 mm line width) ===")
    for n, w in wall_thickness_table(0.40, 0.42):
        print(f"  {n} walls -> {w:.2f} mm")

    print("\n=== 2. VOLUMETRIC FLOW SPEED CAPS: v_max = Q_max / (h * w) ===")
    flow_cases = [
        ("Standard hotend (Q=15, h=0.20, w=0.42)", 15.0, 0.20, 0.42),
        ("High-flow hotend (Q=24, h=0.20, w=0.42)", 24.0, 0.20, 0.42),
        ("0.6 mm draft nozzle (Q=24, h=0.30, w=0.65)", 24.0, 0.30, 0.65),
        ("Try It Yourself §19 (Q=18, h=0.24, w=0.45)", 18.0, 0.24, 0.45),
    ]
    for label, q, h, w in flow_cases:
        v = max_print_speed_mm_s(q, h, w)
        print(f"  {label}: v_max = {v:.1f} mm/s (area = {h * w:.4f} mm^2)")

    print("\n=== 3. HEAT-SET INSERT BOSS GEOMETRY ===")
    inserts = [
        ("M3 standard (OD 4.6-5.0 mm, L 5.7 mm)", 4.0, 2.2, 5.7, 1.3),
        ("M4 standard (OD 5.6-6.3 mm, L 8.1 mm)", 5.6, 2.2, 8.1, 1.4),
    ]
    for name, hole_d, wall, length, extra_depth in inserts:
        boss_od = hole_d + 2.0 * wall
        hole_depth = length + extra_depth
        print(f"  {name}: hole = {hole_d:.1f} mm, boss OD = {boss_od:.1f} mm, depth = {hole_depth:.1f} mm")

    print("\n=== 4. RESIN HOLLOWING SAVINGS (70 x 50 x 40 mm block, 2.5 mm wall, $79/L) ===")
    r_ex = resin_hollow_savings(70.0, 50.0, 40.0, 2.5, 79.0)
    print(
        f"  Solid: {r_ex['solid_ml']:.1f} mL (${r_ex['solid_cost']:.2f}) -> "
        f"Hollow: {r_ex['shell_ml']:.2f} mL (${r_ex['shell_cost']:.2f}), "
        f"saved {r_ex['cavity_ml']:.2f} mL ({r_ex['savings_pct']:.1f}%)"
    )

    print("\n=== 5. TRY IT YOURSELF §17 RESIN HOLLOWING (80 x 60 x 50 mm, 2.0 mm wall, $79/L) ===")
    r_tiy = resin_hollow_savings(80.0, 60.0, 50.0, 2.0, 79.0)
    print(
        f"  Solid: {r_tiy['solid_ml']:.1f} mL (${r_tiy['solid_cost']:.2f}) -> "
        f"Hollow: {r_tiy['shell_ml']:.2f} mL (${r_tiy['shell_cost']:.2f}), "
        f"saved {r_tiy['cavity_ml']:.2f} mL ({r_tiy['savings_pct']:.1f}%)"
    )

    print("\n=== 6. PART 5 RUNNING PROJECT: BENCHTOP SENSOR ENCLOSURE & DESK CABLE DOCK ===")
    # Single-nozzle AMS/MMU: 120 swaps, 0.45 g flush/swap + 10 g prime tower = 64 g waste/plate, 55 s/swap
    ams_1 = multicolor_fdm_scenario(1, 54.0, 120, 0.45, 10.0, 95.0, 55.0)
    ams_6 = multicolor_fdm_scenario(6, 54.0, 120, 0.45, 10.0, 95.0, 55.0)

    # 4-toolhead changer (Snapmaker U1 / Prusa XL+): 120 swaps, 0 g flush + 8 g wipe tower, 5 s/swap
    tc_1 = multicolor_fdm_scenario(1, 54.0, 120, 0.0, 8.0, 95.0, 5.0)
    tc_6 = multicolor_fdm_scenario(6, 54.0, 120, 0.0, 8.0, 95.0, 5.0)

    # 9-toolhead changer (Bambu Lab H3C SwapTek): 120 swaps, 0 g flush + 8 g wipe tower, 6 s/swap,
    # faster gantry (80 min base print per copy thanks to high-speed gantry / mixed-nozzle walls)
    h3c_1 = multicolor_fdm_scenario(1, 54.0, 120, 0.0, 8.0, 80.0, 6.0)
    h3c_6 = multicolor_fdm_scenario(6, 54.0, 120, 0.0, 8.0, 80.0, 6.0)

    # Formlabs Form Studio 1 MSLA (Alpha Resin ~$79/L, 35 um XY, hollowed 28.5 mL + 6.5 mL supports = 35 mL,
    # tilted 30 deg -> Z=84 mm, ~60 mm/hr typical Alpha speed [up to 130 mm/hr Fast], 4 per plate)
    fs1_1 = resin_msla_scenario(1, 4, 28.5, 6.5, 84.0, 60.0, 30.0, 79.0, 0.45)
    fs1_6 = resin_msla_scenario(6, 4, 28.5, 6.5, 84.0, 60.0, 30.0, 79.0, 0.45)

    for label, d in [
        ("Single-nozzle AMS (1 copy)", ams_1),
        ("Single-nozzle AMS (6 copies)", ams_6),
        ("Snapmaker U1 4-Head (1 copy)", tc_1),
        ("Snapmaker U1 4-Head (6 copies)", tc_6),
        ("Bambu H3C SwapTek (1 copy)", h3c_1),
        ("Bambu H3C SwapTek (6 copies)", h3c_6),
    ]:
        print(
            f"  {label:32s}: useful={d['useful_g']:5.1f}g, waste={d['waste_g']:4.1f}g "
            f"({d['waste_per_unit_g']:4.1f}g/u, {d['waste_share_pct']:4.1f}%), "
            f"time={d['total_hr']:5.2f}h ({d['hr_per_unit']:4.2f}h/u), "
            f"cost=${d['cost_per_unit']:.2f}/u"
        )

    waste_reduction_1 = ((ams_1["waste_g"] - tc_1["waste_g"]) / ams_1["waste_g"]) * 100.0
    print(f"  -> Toolchanger waste reduction vs. single-nozzle AMS (1 copy): {waste_reduction_1:.1f}%")

    for label, d in [
        ("Formlabs Form Studio 1 MSLA (1 copy)", fs1_1),
        ("Formlabs Form Studio 1 MSLA (6 copies, 2p)", fs1_6),
    ]:
        print(
            f"  {label:44s}: resin={d['resin_ml_per_unit']:4.1f}mL/u "
            f"(supports {d['support_waste_pct']:4.1f}%), "
            f"print={d['print_hr_total']:4.2f}h ({d['print_hr_per_unit']:4.2f}h/u) "
            f"+ post={d['post_hr_total']:4.2f}h, cost=${d['cost_per_unit']:.2f}/u"
        )

    print("\n=== 7. TRY IT YOURSELF §23 PURGE MATH (200 swaps, 0.60 g/swap + 12 g tower, 40 g part) ===")
    tiy23_1 = multicolor_fdm_scenario(1, 40.0, 200, 0.60, 12.0, 75.0, 55.0)
    tiy23_4 = multicolor_fdm_scenario(4, 40.0, 200, 0.60, 12.0, 75.0, 55.0)
    print(
        f"  1 copy:  waste={tiy23_1['waste_g']:.1f}g, total={tiy23_1['total_g']:.1f}g, "
        f"waste_share={tiy23_1['waste_share_pct']:.1f}%"
    )
    print(
        f"  4 copies: waste={tiy23_4['waste_g']:.1f}g ({tiy23_4['waste_per_unit_g']:.1f}g/u), "
        f"total={tiy23_4['total_g']:.1f}g, waste_share={tiy23_4['waste_share_pct']:.1f}%"
    )


if __name__ == "__main__":
    main()
