# Illustrated assembly guide

**Neural Stack Community Edition | v0.1.0 | GaWDsSHoW**

All figures are CAD renders of distributed or reproducibly generated geometry, not real-world tests. Orange keys and alternate shelf colors are visual aids only. Assemble and evaluate unloaded; see [Safety](SAFETY.md).

## A. Fit-test kit — print first

Print one of each STL in [fit-test](../stl/fit-test/).

| File | Quantity | Feature |
|---|---:|---|
| `male_stud.stl` | 1 | Corner stud |
| `female_socket.stl` | 1 | Underside socket |
| `seam_left.stl` | 1 | Left joining-pocket coupon |
| `seam_right.stl` | 1 | Right joining-pocket coupon |
| `stack_lock_key.stl` | 1 | Common bow-tie key |

### 1. Identify the two stacking test pieces

![Left: male stud. Right: socket upside down so the recess is visible](images/fit-parts.png)

Male stud faces up; flip the female coupon so its recess faces down.

### 2. Lower the socket onto the stud

![Exploded connection at left and seated example at right](images/fit-stud.png)

Nominal peg side clearance is 0.40 mm. The broad faces should contact evenly with gentle hand placement; do not force or hammer. Inspect for wobble, gaps and interference.

### 3. Test the joining key

![Two edge-to-edge coupon halves with raised key and seated key examples](images/fit-key.png)

Place the left and right coupons edge-to-edge, pockets up; the pocket forms a bow-tie shape. Drop the key in from above. Its top should sit slightly recessed, and the finger notch should permit removal. Nominal side clearance is 0.35 mm. Keys locate laterally, not vertically.

**Pass criteria:** both joints seat, broad faces meet evenly, no visible cracking or forced fit, no excessive play, and the key is removable by hand. Record observations; adjust tolerances or slicer calibration if required. Coupons establish fit only, not strength or safety.

## B. Complete modules

### Bill of materials

| Item | One base + one shelf | One base + three shelves |
|---|---:|---:|
| Base quadrants | 4 | 4 |
| Left shelf halves | 1 | 3 |
| Right shelf halves | 1 | 3 |
| Common joining key | 7 | 13 |
| **Total, excluding fit-test coupons** | **13** | **23** |

For N shelves plus base, use 2N shelf halves, four base pieces and 3N+4 keys (5N+8 physical pieces). This is a BOM formula, not a safe expansion limit.

### 1. Assemble the four-piece base

![Four base quadrants separated with four floating bow-tie keys](images/base-exploded.png)

Print each `base_0.stl` through `base_3.stl` once and four copies of `stack_lock_key.stl`. With studs pointing up, arrange with the front toward you:

```text
        REAR
   [base_2] [base_3]
   [base_0] [base_1]
        FRONT
```

Bring the pieces together, aligning the seam pockets, then insert a key in each of the four pockets. The four corner studs should all be flat and level. Use a flat, hard and level floor for bench evaluation. If the base rocks, stop.

### 2. Assemble one shelf

![Two shelf halves separated; three keys floating above the seam](images/tier-exploded.png)

Choose matching left and right STL files of the same pitch. Place halves on a flat surface with the upright posts facing up and rear cable slots aligned. Bring the seam edges together. If using a custom engraved left half, orient its label forward. Drop three keys in their pockets.

The keys restrain separation in the plane of the shelf, but are gravity-retained. Do not lift one half by itself with the other half hanging from the keys.

### 3. Seat the shelf onto the base

![Assembled shelf above base, showing studs and socket alignment](images/seat-base.png)

Support both halves together. Align all four underside sockets with the base studs and lower gently. The shoulders — not the small studs — form the intended vertical bearing surfaces. Verify every bearing face meets, with no gap, force or wobble.

### 4. Add a module from above

![A second shelf suspended over the lower module's four locating studs](images/stack-next.png)

Repeat step 2 for the next module. Support it across both halves, align the four sockets over the four studs, and lower it until all post shoulders meet. Leave the top studs exposed if planning another geometric module.

Do not assume any particular tier count is structurally safe. The empty prototype must be evaluated before any actual loading. Expansion increases the height and can reduce stability. There is no positive upward restraint between shelves.

## C. Disassembly

1. Unload and disconnect everything before changing the stack.
2. Support both halves of the top rack and lift it straight upward; do not twist the studs.
3. Repeat top-down. Remove seam keys only with a module supported flat on a bench.
4. Inspect for cracks, looseness, warping, creep, or other deformation before reuse.

## D. Equipment and finishing

Measure the actual equipment including protrusions, airflow, feet, cable connectors, strain relief and bend radii. Vent and strap slots are not equipment restraints. Do not block ventilation or rely on a printed part to resist a cable pull. Before loading, arrange appropriate independent validation and restraint; see [Safety](SAFETY.md).

If painting, mask every mating surface, bearing shoulder, stud, socket and key pocket. Follow coating-maker requirements. Recheck cured parts with the test coupons before proceeding.
