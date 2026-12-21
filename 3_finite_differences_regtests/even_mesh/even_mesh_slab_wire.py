"""Analytic minus finite-difference forces (and pv_virial of the slab) on even k meshes, steps h = 1, 2, 4, 8 mbohr."""
import re,glob,gzip
def parse(f):
    L=gzip.open(f+".gz","rt").read().splitlines(); F={}; pv={}
    for i,l in enumerate(L):
        m=re.match(r" DEBUG\|\s+(\d+)\s+([xyz])\s+(\S+)\s+(\S+)\s+\S+\s+\S+$",l)
        if m: F[(int(m[1]),m[2])]=(float(m[3]),float(m[4]))
        for key in ("Numerical","Analytical"):
            if l.startswith(f" DEBUG| {key} pv_virial"):
                pv[key]=[[float(x) for x in L[i+k].split()[1:]] for k in (1,2,3)]
    return F,pv
for c in ("08_4_4_1","09_4_1_1"):
    R={dx:parse(f"{c}_dx{dx}/run.out") for dx in ("0.001","0.002","0.004","0.008")}
    print("==",c,"analytic - FD for h = 0.001 0.002 0.004 0.008 bohr")
    for k in sorted(R["0.001"][0]):
        a=R["0.001"][0][k][1]
        print(f"  F{k[0]}{k[1]} {a:+.8f} "+" ".join(f"{a-R[d][0][k][0]:+.1e}" for d in R))
    if "Numerical" in R["0.001"][1]:
        for i,j in ((0,0),(0,1),(1,1)):
            a=R["0.001"][1]["Analytical"][i][j]
            print(f"  pv{'xyz'[i]}{'xyz'[j]} {a:+.8f} "+" ".join(f"{a-R[d][1]['Numerical'][i][j]:+.1e}" for d in R))
