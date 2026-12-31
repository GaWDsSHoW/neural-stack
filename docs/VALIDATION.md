# Engineering validation — v0.1.0

The geometry checks documented here verify digital mesh properties only. They do not establish physical fit, load capacity, printability, thermal behavior or safe stack sizing.

## Digital checks and reproduction

- Default exports: 6 stock module halves, 4 base quadrants, 1 common key, 5 coupon files (one is a copy of the common key geometry), 1 example engraved left half — 17 files total.
- Each checked STL is a positive-volume, connected shell, screened for edge incidence, winding, degenerate triangles and nominal 255 × 155 × 170 mm envelope.
- CAD interference tests sample the left half of a 118 mm module with a 100 mm module above it; a base quadrant and 118 mm module; and the center key seated across the 118 mm shelf seam. The bearing-plane tests introduce 0.01 mm separation to exclude zero-thickness contact. Tests are static and do not screen insertion paths, all custom parameter combinations or loading.
- The only physical verification planned first is unloaded dimensional coupon fit.
- The GitHub workflow is supplied but has not run on GitHub yet. No continuous integration status is claimed.

Run:

```sh
python3 scripts/export_stls.py --output build/stl --jobs 2
python3 scripts/validate_meshes.py --input build/stl
python3 scripts/check_interference.py
```

[Machine-readable build and test output](validation-report.txt) records locally executed checks. See [Safety](SAFETY.md) for unresolved physical validation requirements.
