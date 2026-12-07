# Validation on 7 December 2026

- All 14 Figure entry points start with `--help` without reading data or running analyses.
- Twelve regression tests using explicitly synthetic inputs passed. They check exact permutations against independent calculations, batch coefficients against explicit OLS, pairing by IDs, invalid independent-unit reuse, missing ratios, observed sleep coverage, SEM, animal-level histology weighting and the human CCA/density pipeline.
- Five selected source modules retain unchanged function definitions or unchanged file contents, checked against local source hashes.
- Figure 6: the scored-hourly-to-interval adapter reproduces all six final sleep Welch comparisons against the preserved verified tables. The largest absolute P-value difference was below 1e-14.
- Figure 5: final bilateral-section-to-mouse c-Fos aggregation reproduces the final sample sizes and the manuscript-rounded Welch result. Compound acquisition-round/animal keys were preserved.
- The source-only manifest checker passed before packaging. No experimental input tables or local record inventories enter the archive.

Other Figure adapters have structural and mathematical checks but have not all
been numerically matched to their final manuscript tables. Raw EEG scoring,
video tracking, image registration and extraction are outside this release.
No claim of complete manuscript reproduction is made.

Run the synthetic checks from the repository root with:

```sh
python -B -m unittest discover -s tests -v
python -B check_release.py
```

Use `-B` to keep interpreter caches out of the upload directory. Any intentional
source changes require a reviewed, refreshed MANIFEST_SHA256.json before packaging.
