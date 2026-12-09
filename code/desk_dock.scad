// ============================================================================
// Modular Benchtop Sensor Enclosure & 3-Channel Desk Cable Dock
// Companion Parametric CAD Model for:
//   The "Pro Enough" Guide to 3D Printing & CAD (Part 5, §§25-30)
//
// Compatible with OpenSCAD 2021.01+ and 2026.x release builds.
// Set `render_part` below to export individual pieces as 3MF or STL:
//   "base"     -> Enclosure base + integrated 3-channel desk cable dock
//   "lid"      -> Snap-in top lid with M3 countersunk screw holes
//   "badge"    -> Separate contrast-color lid badge (for multi-material/AMS)
//   "coupon"   -> Fast 12-minute tolerance test coupon (1 corner + boss + lip)
//   "assembly" -> Exploded preview of all parts together
// ============================================================================

/* [Render Mode] */
render_part = "assembly"; // ["assembly", "base", "lid", "badge", "coupon"]

/* [Core Dimensions (mm)] */
pcb_len         = 66.0;   // Measured sensor PCB length
pcb_wid         = 44.0;   // Measured sensor PCB width
pcb_clear       = 0.80;   // Radial clearance around PCB for easy drop-in
wall_t          = 2.52;   // 6 x 0.42 mm perimeters (FDM) / solid > 2.0 mm (MSLA)
floor_t         = 2.40;   // 12 x 0.20 mm layers
outer_h         = 34.0;   // Base enclosure height (excluding lid)
corner_r        = 4.0;    // Vertical corner fillet radius
bed_chamfer     = 1.2;    // 45-degree bottom chamfer (prevents elephant's foot)

/* [Fit & Fastener Parameters (mm)] */
fit_clear       = 0.25;   // Tuned snug sliding clearance for lid lip (start 0.20-0.25)
lid_t           = 2.40;   // Top lid plate thickness
lid_lip_h       = 4.00;   // Engagement depth of lid skirt inside base
m3_insert_d     = 4.00;   // Hole diameter for standard M3 brass heat-set insert
m3_insert_depth = 7.00;   // Hole depth (5.7 mm insert + 1.3 mm melt clearance)
m3_boss_od      = 8.40;   // Boss OD = 4.0 mm hole + 2 x 2.2 mm wall
m3_screw_clear  = 3.40;   // Lid clearance hole for M3 machine screw
m3_head_d       = 6.00;   // Counterbore diameter for M3 socket head cap screw
m3_head_h       = 1.60;   // Counterbore recess depth in lid

/* [Desk Cable Dock Wing (mm)] */
dock_len        = 34.0;   // Length of cable-comb wing extending along +X
cable_count     = 3;      // Number of USB-C / charging cable channels
cable_d         = 4.80;   // Nominal cable jacket diameter (mm)
cable_gap       = 3.60;   // Top entry slot width (narrower than cable_d for retention)

/* [Ports & Vents (mm)] */
usbc_w          = 10.6;   // USB-C plug housing width + clearance
usbc_h          = 4.8;    // USB-C plug housing height + clearance
usbc_z          = 11.0;   // Center height of USB-C cutout above base floor
vent_slot_d     = 4.0;    // Teardrop vent hole diameter

/* [Resolution] */
$fn = 48;

// Derived master dimensions (no magic numbers!)
inner_l = pcb_len + 2 * pcb_clear;
inner_w = pcb_wid + 2 * pcb_clear;
outer_l = inner_l + 2 * wall_t;
outer_w = inner_w + 2 * wall_t;

boss_inset_x = outer_l / 2 - wall_t - m3_boss_od / 2 + 0.6;
boss_inset_y = outer_w / 2 - wall_t - m3_boss_od / 2 + 0.6;

// ============================================================================
// Utility Primitives
// ============================================================================

// Rounded rectangle centered on XY
module rounded_rect_2d(l, w, r) {
    offset(r = r)
        square([l - 2 * r, w - 2 * r], center = true);
}

// Extruded body with a clean 45-degree bed-side chamfer on Z = 0
module chamfered_box(l, w, h, r, c) {
    hull() {
        linear_extrude(height = 0.01)
            rounded_rect_2d(l - 2 * c, w - 2 * c, max(0.4, r - c));
        translate([0, 0, c])
            linear_extrude(height = 0.01)
                rounded_rect_2d(l, w, r);
    }
    translate([0, 0, c])
        linear_extrude(height = h - c)
            rounded_rect_2d(l, w, r);
}

// Self-supporting 45-degree teardrop hole oriented along the Y or X axis
module teardrop_2d(d) {
    r = d / 2;
    union() {
        circle(r = r);
        polygon(points = [
            [-r * cos(45), r * sin(45)],
            [ r * cos(45), r * sin(45)],
            [ 0,           r / sin(45)]
        ]);
    }
}

// ============================================================================
// Part 1: Enclosure Base + Integrated 3-Channel Desk Cable Dock
// ============================================================================
module enclosure_base() {
    difference() {
        union() {
            // Main sensor enclosure shell with 45-deg bottom chamfer
            chamfered_box(outer_l, outer_w, outer_h, corner_r, bed_chamfer);

            // Integrated 3-channel desk cable dock wing on +X side
            translate([outer_l / 2 + dock_len / 2 - wall_t, 0, 0])
                chamfered_box(dock_len + wall_t, outer_w * 0.86, 16.0, 3.0, bed_chamfer);
        }

        // Hollow interior cavity for sensor PCB
        translate([0, 0, floor_t])
            linear_extrude(height = outer_h)
                rounded_rect_2d(inner_l, inner_w, max(1.0, corner_r - wall_t));

        // USB-C port cutout on -X wall (chamfered top edge avoids supports)
        translate([-outer_l / 2 - 1, 0, floor_t + usbc_z])
            rotate([0, 90, 0])
                linear_extrude(height = wall_t + 4)
                    hull() {
                        translate([0, -(usbc_w - usbc_h) / 2]) circle(d = usbc_h);
                        translate([0,  (usbc_w - usbc_h) / 2]) circle(d = usbc_h);
                    }

        // Self-supporting teardrop airflow vents on +Y and -Y walls
        for (side = [-1, 1]) {
            for (ix = [-18, -6, 6, 18]) {
                translate([ix, side * (outer_w / 2 + 1), outer_h * 0.58])
                    rotate([90, 0, 0])
                        linear_extrude(height = wall_t + 4, center = true)
                            teardrop_2d(vent_slot_d);
            }
        }

        // Three retention channels in the cable dock wing (snap-in neck)
        dock_x0 = outer_l / 2 + dock_len / 2;
        channel_span = outer_w * 0.62;
        for (i = [0 : cable_count - 1]) {
            cy = -channel_span / 2 + i * (channel_span / (cable_count - 1));
            // Lower circular cradle for cable jacket
            translate([dock_x0, cy, 10.5])
                rotate([0, 90, 0])
                    cylinder(d = cable_d + 0.4, h = dock_len + 8, center = true);
            // Narrower upper retention slot so cables click in gently
            translate([dock_x0, cy, 14.2])
                cube([dock_len + 8, cable_gap, 6.0], center = true);
            // Chamfered lead-in flare at the top of each cable slot
            translate([dock_x0, cy, 16.2])
                rotate([45, 0, 0])
                    cube([dock_len + 8, 3.2, 3.2], center = true);
        }
    }

    // Four corner M3 brass heat-set insert bosses + PCB standoffs
    for (sx = [-1, 1], sy = [-1, 1]) {
        translate([sx * boss_inset_x, sy * boss_inset_y, floor_t]) {
            difference() {
                cylinder(d = m3_boss_od, h = outer_h - floor_t);
                translate([0, 0, outer_h - floor_t - m3_insert_depth])
                    cylinder(d = m3_insert_d, h = m3_insert_depth + 0.5);
                // 0.6 mm top lead-in chamfer for effortless heat-set alignment
                translate([0, 0, outer_h - floor_t - 0.6])
                    cylinder(d1 = m3_insert_d, d2 = m3_insert_d + 1.0, h = 0.7);
            }
        }
    }
}

// ============================================================================
// Part 2: Snap-In Lid (with recessed multicolor badge pocket & M3 holes)
// ============================================================================
module enclosure_lid() {
    difference() {
        union() {
            // Outer top lid plate
            linear_extrude(height = lid_t)
                rounded_rect_2d(outer_l, outer_w, corner_r);

            // Inner alignment skirt offset inward by `fit_clear`
            translate([0, 0, lid_t])
                difference() {
                    linear_extrude(height = lid_lip_h)
                        rounded_rect_2d(
                            inner_l - 2 * fit_clear,
                            inner_w - 2 * fit_clear,
                            max(0.8, corner_r - wall_t)
                        );
                    // Hollow skirt center to clear PCB components & corner bosses
                    translate([0, 0, -0.5])
                        linear_extrude(height = lid_lip_h + 1)
                            rounded_rect_2d(
                                inner_l - 2 * fit_clear - 4.0,
                                inner_w - 2 * fit_clear - 4.0,
                                1.0
                            );
                    // Corner boss notches in the alignment skirt
                    for (sx = [-1, 1], sy = [-1, 1]) {
                        translate([sx * boss_inset_x, sy * boss_inset_y, -0.5])
                            cylinder(d = m3_boss_od + 2 * fit_clear + 0.6, h = lid_lip_h + 1);
                    }
                }
        }

        // Four M3 clearance + counterbore holes
        for (sx = [-1, 1], sy = [-1, 1]) {
            translate([sx * boss_inset_x, sy * boss_inset_y, -0.5]) {
                cylinder(d = m3_screw_clear, h = lid_t + lid_lip_h + 2);
                cylinder(d = m3_head_d, h = m3_head_h + 0.5);
            }
        }

        // Flush 0.60 mm (3 layers) recessed pocket on bottom face (Z = 0) for
        // multicolor AMS / toolchanger badge print-in-place
        translate([0, 0, -0.05])
            linear_extrude(height = 0.65)
                rounded_rect_2d(34.0, 14.0, 2.5);
    }
}

// ============================================================================
// Part 3: Contrast-Color Lid Badge (flush 0.60 mm inlay for multi-material)
// ============================================================================
module lid_badge() {
    difference() {
        linear_extrude(height = 0.60)
            rounded_rect_2d(34.0 - 2 * 0.10, 14.0 - 2 * 0.10, 2.4);
        translate([0, 0, -0.1])
            linear_extrude(height = 0.80)
                text("ENV-01", size = 6.2, halign = "center", valign = "center",
                     font = "Liberation Sans:style=Bold");
    }
}

// ============================================================================
// Part 4: Fast 12-Minute Corner Calibration Coupon (prints before full box!)
// ============================================================================
module calibration_coupon() {
    intersection() {
        enclosure_base();
        translate([outer_l / 2 - 14, outer_w / 2 - 14, outer_h - 14])
            cube([30, 30, 30], center = true);
    }
    translate([outer_l / 2 + 12, outer_w / 2 - 14, 0])
        intersection() {
            enclosure_lid();
            translate([outer_l / 2 - 14, outer_w / 2 - 14, 4])
                cube([30, 30, 16], center = true);
        }
}

// ============================================================================
// Scene Dispatch
// ============================================================================
if (render_part == "base") {
    enclosure_base();
} else if (render_part == "lid") {
    enclosure_lid();
} else if (render_part == "badge") {
    lid_badge();
} else if (render_part == "coupon") {
    calibration_coupon();
} else {
    // Exploded assembly view
    color("SteelBlue") enclosure_base();
    translate([0, 0, outer_h + 14])
        rotate([180, 0, 0]) {
            color("SlateGray") enclosure_lid();
            color("DarkOrange") lid_badge();
        }
}
