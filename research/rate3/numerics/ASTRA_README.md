# Astra's scripts and data in this folder (copied 2026-10-06)

The fourth bundle, `mmx_longpair_investigation/`, was first placed in `outreach/`; the user has since moved it into
`Astra/`. It is copied the same way:
- notes: `../astra_longpair.md`;
- scripts: `check_double_centering.py`, `check_latitude_fibres.py`, `check_norm_identities.py`;
- outputs: `data/astra_longpair/`;
- `exact_rotations.py` and `kernel_reference.py` were byte-identical copies of `check_midpoints.py` and
  `check_kernel.py`, so they are now one-line import shims;
- its `inherited_proofs/` are identical to `../astra_sf_proof.md` and `../astra_offdiag.md`.

Re-run on school-server: `latitude_fibre_checks.json` and `norm_identity_checks.json` are identical, and
`double_centering_checks.json` agrees to 1e-14.

The originals are in `research/rate3/Astra/`, which is left untouched. Its three bundles are:
- `memory_magic_spectral_research/`: spectral data of the Hecke operator on V_j^C;
- `mmx_sf_proof/`: the SF criterion and identities;
- `mmx_offdiag_continuation/`: midpoint decomposition and short quotients.

Bundles five and six were added on 2026-10-07: `Astra/mmx_endpoint_attempt/` and `Astra/mmx_endpoint_correlation/`.
The files `Astra/PROOF_UPDATE copy.md` and `copy 2.md` are identical to their PROOF_UPDATE files.
- Notes: `../astra_endpoint_attempt.md`, `../astra_endpoint_correlation.md`.
- Scripts: `check_endpoint_algebra.py`, `check_finite_identities.py`, `certify_no_diagonal_cauchy.py`,
  `check_funk_model.py`, `probe_root.py`, `probe_axes.py`. The probes read the spectral cache in
  `data/astra_spectral/`.
- Outputs: `data/astra_endpoint/`.
- Their `exact_rotations.py` and `kernel_reference.py` are again byte-identical to `check_midpoints.py` and
  `check_kernel.py`, so the existing shims serve them.
- Re-run on school-server: every JSON output agrees to within 1e-9, and the certificate reproduces; only the recorded
  elapsed time differs. `probe_axes.py` was not re-run.

## Where things went

| Kind | Location | From |
|---|---|---|
| Notes | `../astra_spectral_notes.md`, `../astra_sf_proof.md`, `../astra_offdiag.md` | RESEARCH_NOTES.md, PROOF_STATUS.md, PROOF_UPDATE.md |
| Scripts | this folder (`*.py`, `stable_harmonics.cpp`) | all three bundles |
| Requirements | `requirements_astra.txt` | spectral bundle |
| Spectral cache | `data/astra_spectral/spectral_data/` (502 `.npz`, 34 MB) | spectral bundle |
| Spectral outputs | `data/astra_spectral/*.json`, `spectral_scan.log`, `MANIFEST.json` | spectral bundle |
| SF outputs | `data/astra_sf/` (`root_energy.npz`, `identity_validation.json`, `verification_stdout.txt`, `MANIFEST.json`) | mmx_sf_proof |
| Off-diagonal outputs | `data/astra_offdiag/*.json` | mmx_offdiag_continuation |

Our own outputs `orbit_20_24.txt` and `orbit_28_30.txt` were moved to `data/` as well.

**Changes to the copies.** Only the data and output paths changed, so that the scripts run from this folder. Each
copied script has a one-line header saying so. The changed scripts are:
- `analyze_spectrum.py`, `probe_supnorm.py`, `hecke_spectral.py`, `validate_high_degree.py` and `vertical_energy.py`
  read the spectral cache from `data/astra_spectral/spectral_data/`;
- `verify_identities.py` and `root_energy.py` import the modules here and write to `data/astra_sf/`;
- `check_*.py` write to `data/astra_offdiag/`.

The sha256 sums in the copied `MANIFEST.json` files therefore refer to the originals.

## Who wrote what

Astra's scripts:
- spectral bundle: `stable_harmonics.{cpp,py}`, `hecke_spectral.py`, `exact_hecke.py`, `analyze_spectrum.py`,
  `probe_supnorm.py`, `vertical_energy.py`, `validate_orbit.py`, `validate_states_exact.py`,
  `validate_high_degree.py`, `validate_negative_control.py`;
- SF bundle: `verify_identities.py`, `root_energy.py`;
- off-diagonal bundle: `check_midpoints.py`, `check_kernel.py`, `check_fusion.py`.

Ours: `sl.c`, `caps.c`, `orbit.c`, `zonal.c`, `brute.py`, `analyze.py`, `moments.py`, `bandstats.py`.

## Reproduction (Python 3 with NumPy, SciPy, SymPy; run from this folder)

```sh
c++ -O3 -std=c++17 -shared -fPIC stable_harmonics.cpp -o libstable_harmonics.so
export OPENBLAS_NUM_THREADS=1
python hecke_spectral.py --max-j 1000          # reuses the cache in data/astra_spectral/spectral_data
python analyze_spectrum.py > data/astra_spectral/spectrum_analysis.json
python exact_hecke.py > data/astra_spectral/exact_validation.json
python validate_orbit.py > data/astra_spectral/orbit_validation.json
python validate_states_exact.py > data/astra_spectral/distinct_states_validation.json
python vertical_energy.py > data/astra_spectral/vertical_energy_results.json
python probe_supnorm.py --j 800
python verify_identities.py                    # -> data/astra_sf/identity_validation.json
python root_energy.py                          # -> data/astra_sf/root_energy.npz
python check_midpoints.py; python check_kernel.py; python check_fusion.py   # -> data/astra_offdiag/
```

## Check after copying (school-server, 2026-10-06)

- `check_fusion.py` and `check_midpoints.py` reproduce their JSON outputs identically.
- `check_kernel.py` agrees to floating-point noise: relative differences ≈ 1e-13, with NumPy 1.26 and SciPy 1.10
  against Astra's NumPy 2.3 and SciPy 1.17.
- `verify_identities.py` gives max relative error 2.45e-14, against Astra's 2.16e-14.
- `root_energy.py` reproduces the root-energy table.
- The root energy is also reproduced independently from word enumeration by our `zonal.c` (RESULTS, Test G).
