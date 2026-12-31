# Customization and interface contract

Open [cad/neural_stack.scad](../cad/neural_stack.scad) in OpenSCAD. The Customizer exposes export part, pitch, label size and joint clearances. The default geometry is a single compatibility family; the family footprint and corner locations are fixed in this release.

| Parameter | Default | Purpose |
|---|---:|---|
| `part` | `assembly` | Select a single export or preview |
| `pitch_mm` | 100 | Shelf-to-shelf pitch; geometric range 60–164 mm |
| `label` | empty | Optional ASCII-friendly name, maximum 12 characters; inspect font/width |
| `label_size_mm` | 9 | 4–9 mm; decrease for longer labels |
| `quadrant` | 0 | Base quadrant 0–3 |
| `clearance` | 0.40 | Nominal side clearance of stud pocket |
| `keyClear` | 0.35 | Nominal offset of the seam-key pocket |
| `assembly_pitches`, `assembly_labels` | example arrays | Preview only, not stock export |

Pitch is the height from one shelf's underside to the next shelf's underside. Clear space above the tray deck is pitch minus 14 mm. A stand-alone printed half is pitch + 5.9 mm tall. The full geometric range is not physically qualified; for the stock 255 × 155 × 170 mm benchmark, verify the slicer and machine before custom exports. Longer labels can approach the tray edge, so always render and inspect the engraving before exporting.

## Example: custom 125 mm module

From the repo root, with OpenSCAD on PATH:

```sh
openscad -o node_left.stl -D 'part="left"' -D 'pitch_mm=125' -D 'label="NODE 02"' cad/neural_stack.scad
openscad -o node_right.stl -D 'part="right"' -D 'pitch_mm=125' cad/neural_stack.scad
```

Use the same pitch for both halves. On other shells, use equivalent quoting or adjust the values in the GUI. Select F6 render before exporting an STL through the GUI. The name is recessed into the left fascia only, so the seam does not cut through letters. These commands demonstrate the source's geometric parameterization; custom parts also need their own checks and physical evaluation.

![Generic NODE 01 example, using the supplied sample left STL](images/label-example.png)

## Family interface (nominal geometry)

| Feature | Value |
|---|---|
| Assembled tray outside | 280 × 244 mm |
| Tray deck thickness | 14 mm |
| Corner center coordinates | (17,17), (263,17), (17,227), (263,227) in tray coordinates |
| Post body | 28 × 28 mm; 34 mm flared foot |
| Clear width at upright / flared foot | 218 / 212 mm |
| Nominal stud | 14 mm square, 6 mm nominal rise, tapered lead-in |
| Peg-pocket clearance | 0.40 mm per side at stock setting |
| Seam key | 46 × 22 × 5 mm bow-tie |
| Key pocket offset / depth | 0.35 mm nominal per side / 5.25 mm depth |
| Shelf key centers | X=140; Y=14,122,230 mm |
| Base dimensions | 300 × 300 × 16 mm plus studs |
| Base tray offsets | +10 mm X, +28 mm Y |

Front is Y=0, left is X=0 in assembly coordinates. The STL export rotates the halves to print with the 244 mm dimension along bed X. Use the assembly preview to inspect correct orientation. All size and clearance values are geometric, not calibrated physical results.

Changing width, depth, post center, socket shape or key interface creates a new compatibility family. Do not simply scale these files. Such a fork needs consistent mating geometry, new coupons, material and physical evaluation, and a distinct compatibility identifier.
