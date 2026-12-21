# RI-RS RPA with k-points for slabs and wires: benchmark

Inputs, outputs and scripts for the CP2K pull request "RI-RS RPA with k-points for slabs and wires: energy, forces and slab stress" (builds on cp2k/cp2k#7161). All runs: CP2K psmp, GCC/OpenMPI (foss/2025b), 2 MPI ranks. Paths and user names are replaced by `<RUN_DIR>`. Wavefunction and restart files are left out, large outputs are gzipped.

Binaries: `runtime_v12` is an earlier state of this pull request; the later changes (review fixes) touch only error checks, printing and the threshold for rounding-noise eigenvalues of V(0), and every regtest gives the same values. `runtime_diag` is the final state plus temporary diagnostic prints of the eigenvalues of V(0) (lines `DIAG`). `master` is the current CP2K master. `python3 read_results.py` prints all numbers below from the outputs.

## Table of all test cases

| Folder | System, settings | What is checked | Result |
|---|---|---|---|
| `1_energy_k_convergence/{hBN,MoS2,WSe2}/kN` | monolayers, aug-DZVP-MOLOPT-GTH tier 2, `PERIODIC XY`, N×N×1 with N = 3…12 (hBN), 3…9 (MoS₂), 3…10 (WSe₂), odd and even N | E<sup>EXX</sup>, E<sub>c</sub>, total energy vs k mesh | smooth convergence for odd and even N; total energy N = 9 vs 10: 1.5 meV (hBN), 3.9 meV (WSe₂) per cell |
| `2_vacuum_2d_vs_3d/` | H₂ on a hexagonal lattice, `5x5x1`, cell height c = 8, 12, 16, 24 Å; `2d_*` `PERIODIC XY`, `3d_*` `PERIODIC XYZ` with this pull request, `master_3d_*` with the current CP2K master | independence of the vacuum; 3D unchanged | `PERIODIC XY`: E<sup>EXX</sup> −18.1683 eV for every c (spread 4e-7 Ha = 0.01 meV); 3D: −18.1705…−18.1772 eV; 3D with this pull request = current CP2K master to 1e-11 Ha |
| `3_finite_differences_regtests/08_*`, `09_*` | regtests 08 (slab) and 09 (wire) with `3x3x1` / `3x1x1`, `DEBUG` with steps h = 1 and 2 mbohr; `finite_differences_odd_mesh.py` | analytic forces and pv_virial vs central finite differences | Richardson-extrapolated deviation ≤ 4.3e-8 Ha/bohr (slab forces), ≤ 3.5e-8 Ha (slab pv_virial), ≤ 9.3e-8 Ha/bohr (wire forces) |
| `3_finite_differences_regtests/even_mesh/` | the same inputs on `4x4x1` / `4x1x1`, h = 1, 2, 4, 8 mbohr; and 3D (`PERIODIC XYZ`, `4x4x1`) with this pull request (`3d_v14_*`) and the current CP2K master (`3d_master_*`); `even_mesh_slab_wire.py`, `even_mesh_3d_current_master.py` | finite differences on even meshes | deviation shrinks as 1/h (1e-5 at h = 1 mbohr, 3e-6 at 4 mbohr): rounding noise of about 1e-8 Ha in the energy, present in the same size in 3D with the current CP2K master; analytic forces in 3D identical with and without this pull request |
| `4_stress_debug_hBN/` | hBN, `PERIODIC XY`, `3x3x1`, `DEBUG` | analytic vs numerical pv_virial | deviation xx 3.5e-5, xy −4.2e-6, yy 9.7e-6 Ha |
| `5_hBN_symmetry/` | hBN, DZVP-MOLOPT-SR-GTH, `3x3x1`, RS_AO_RATIO 24, RI_AO_RATIO 10; cell angle 120° and 60° (`_b60`), rotated by 30° (`_rot30`); 3D runs with this pull request (`a12_ri10_3d`) and the current CP2K master (`master3d*`: RI_AO_RATIO 3, 6, 10 at RS_AO_RATIO 24, and RI_AO_RATIO 3 at RS_AO_RATIO 6) | hexagonal symmetry of the stress (xx = yy, xy = 0) | `PERIODIC XY`: xx 7538, yy 7546, xy −21 bar; same for the 60° cell and the rotated cell; the current CP2K master in 3D gives 5565/5572/−24 bar at RI_AO_RATIO 10 (same as this pull request in 3D) and also breaks the symmetry at low settings: 5945/5288/−414 bar (RI_AO_RATIO 6), 5114/5150/248 bar (RI_AO_RATIO 3), 16580/9739/−864 bar (RI_AO_RATIO 3, RS_AO_RATIO 6): AUTO_RI and RI-RS grid, not this pull request |
| `6_production_forces_stress/{hBN,MoS2,WSe2}/kN_v12` | monolayers, aug-DZVP-MOLOPT-GTH tier 2, RI_AO_RATIO 3, RS_AO_RATIO 12, N = 3, 4, 5 | forces and in-plane stress at production settings | all runs finish; at RI_AO_RATIO 3 the stress is not converged in the RI basis (hBN `3x3x1` xx 3976, yy 3318 bar) |
| `6_production_forces_stress/*/k3_v15ri10`, `WSe2/k3_diagri10*`, `hBN/k3_masterri10_3d` | the same with RI_AO_RATIO 10, `3x3x1`; hBN also 3D with the current CP2K master | RI convergence of the stress; V(0) eigenvalues | hBN xx 2821, yy 2683 bar; MoS₂ −9306/−9301 bar; WSe₂ −5488/−5472 bar. WSe₂: V(0) has one physical negative eigenvalue (−5.5 Ha, weight 0.95 in the charge direction) and rounding-noise eigenvalues ≥ −6e-10 Ha (largest 55.5 Ha), which are left out as at q ≠ 0 |

## Scripts

- `read_results.py`: prints the numbers of the table from the outputs.
- `3_finite_differences_regtests/finite_differences_odd_mesh.py`, `even_mesh/even_mesh_slab_wire.py`, `even_mesh/even_mesh_3d_current_master.py`: analytic minus finite-difference forces and pv_virial.
- `run_one_t.sh`, `run_v12.sh`, `1_energy_k_convergence/run_login.sh`: how the runs were started.
