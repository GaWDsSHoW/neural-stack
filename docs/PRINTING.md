# Print preparation

The provided STL models are pre-oriented with the long shelf dimension along bed X. Default envelopes fit within the nominal 255 × 155 × 170 mm build-volume benchmark used in CAD checks; actual usable bed area and printer clearance must be checked. Base pieces are 150 × 150 mm, with limited space for a brim on a 155 mm bed. A printer with different dimensions may require a different orientation or a redesigned, revalidated family.

- Print the five [fit-test files](../stl/fit-test/) first.
- For dimensional PLA coupons only, a starting profile is 0.20 mm layers, 5 perimeters, 35% infill, 5 top/bottom layers, and the filament maker's recommended thermal profile.
- This profile is **not an approved structural print specification**. Layer bonding, temperatures, print orientation, material, infill, wear, creep and restraint must be independently evaluated.
- Keep shelves flat, posts upward. Keys lie flat. The female socket opening faces the bed. Never stand the long shelf halves on their ends.
- Inspect slicer previews of tapered socket ceilings and engraved recesses; a small bridge or localized removable support may be needed. No support-free guarantee.
- Allow the parts to cool. Avoid shrinking or scaling mating files independently, and avoid uncontrolled sanding of structural surfaces.
- If using a brim, verify all edges remain in the printable region (2 mm is the nominal cap in the 155 mm direction for a base quadrant).
- Let the slicer calculate material and time. Solid CAD volume is not the expected filament consumption.
- If you alter fit clearance, regenerate and print the corresponding coupons and mating parts consistently; never force a fit.

PLA may creep under sustained loads or soften when heated. Different materials do not automatically establish a safe working load. Please read [Safety](SAFETY.md).
