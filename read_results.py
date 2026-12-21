"""Print the numbers of the README tables from the CP2K outputs of this repository."""
import glob, gzip, os, re

def text(path):
    return gzip.open(path, "rt").read() if path.endswith(".gz") else open(path).read()

def out(d):
    f = sorted(glob.glob(f"{d}/*.out") + glob.glob(f"{d}/*.out.gz"))
    return text(f[0]) if f else ""

def last(pattern, s):
    m = re.findall(pattern, s)
    return float(m[-1]) if m else None

def pv_debug(s):
    L = s.splitlines(); r = {}
    for i, l in enumerate(L):
        for key in ("Numerical", "Analytical"):
            if l.startswith(f" DEBUG| {key} pv_virial"):
                r[key] = [[float(x) for x in L[i + k].split()[1:]] for k in (1, 2, 3)]
    return r

def stress_bar(s):
    """xx, yy, xy of the last analytical stress tensor [bar]"""
    m = re.findall(r"STRESS\| Analytical stress tensor \[bar\]\n.*\n STRESS\|\s+x\s+(\S+)\s+(\S+)\s+\S+\n STRESS\|\s+y\s+\S+\s+(\S+)", s)
    return (float(m[-1][0]), float(m[-1][2]), float(m[-1][1])) if m else None

def forces(s):
    """last block of FORCES| lines: [(x, y, z) per atom]"""
    m = re.findall(r"^ FORCES\|\s+\d+\s+(\S+)\s+(\S+)\s+(\S+)\s+\S+$", s.split("FORCES| Atomic forces")[-1], re.M)
    return [tuple(float(v) for v in x) for x in m]

E_X = r"RI-RS-RPA\| Exact exchange energy E\^EXX:\s+(\S+)"
E_C = r"RI-RS-RPA\| RPA correlation energy E_c\^RPA:\s+(\S+)"
E_T = r"ENERGY\| Total FORCE_EVAL \( QS \) energy \[hartree\]\s+(\S+)"

print("== 1 k-mesh convergence (Ha)")
for m in ("hBN", "MoS2", "WSe2"):
    for d in sorted(glob.glob(f"1_energy_k_convergence/{m}/k*"), key=lambda x: int(x.split("k")[-1])):
        s = out(d); print(f"{m:5s} {os.path.basename(d):4s} E_tot {last(E_T, s)}  E_x {last(E_X, s)}  E_c {last(E_C, s)}")
print("== 2 vacuum (Ha); 3d_* with this pull request, master_3d_* with the current CP2K master")
for d in sorted(glob.glob("2_vacuum_2d_vs_3d/*_c*"), key=lambda x: (x.split('/')[-1].split('_c')[0], int(x.split('_c')[-1]))):
    s = out(d); print(f"{os.path.basename(d):13s} E_x {last(E_X, s)}  E_c {last(E_C, s)}  E_tot {last(E_T, s)}")
print("== 4 hBN: analytic - numerical pv_virial (Ha)")
p = pv_debug(out("4_stress_debug_hBN"))
print(" ".join(f"{k} {p['Analytical'][i][j]-p['Numerical'][i][j]:+.1e}" for k, i, j in (("xx", 0, 0), ("xy", 0, 1), ("yy", 1, 1))))
print("== 5/6 forces (Ha/bohr) and stress xx yy xy (bar)")
for d in sorted(glob.glob("5_hBN_symmetry/*")) + sorted(glob.glob("6_production_forces_stress/*/*")):
    s = out(d)
    f = forces(s); st = stress_bar(s)
    if not f: continue
    print(f"{d:52s} max|F| {max(max(abs(v) for v in a) for a in f):.1e}  stress {st}")
