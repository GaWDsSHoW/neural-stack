# Contributing to Neural Stack

Thank you for improving the design. Please create small, focused changes with an explanation, reproducible steps, photographs or CAD evidence and relevant tests.

- Keep the stock interface compatible unless the change is explicitly a new family.
- Include modified editable CAD, regenerated STLs and updated documentation where relevant.
- Run `python3 scripts/export_stls.py --output build/stl --jobs 2`, validate both checked-in and exported models using the validation script, and run the sampled CAD interference checks.
- For dimensional fit reports, include printer, nozzle, polymer, layer height, actual measured clearances, warping, orientation and photographs. Do not disclose private information in images.
- Distinguish observations, digital checks and actual mechanical or thermal evaluations.
- Avoid declaring any working-load rating based on anecdotal tests.
- Keep required attribution, license and modification notices. By submitting an intended contribution, confirm you have the right to provide it under the repository's stated CERN-OHL-S-2.0 terms.

Report issues with the provided templates. Review is at the maintainer's discretion.
