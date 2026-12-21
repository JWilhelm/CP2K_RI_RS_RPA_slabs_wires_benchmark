"""The same check in 3D (PERIODIC XYZ, 4x4x1) with this pull request (v14) and the current CP2K master."""
import re,gzip
def parse(f):
    L=gzip.open(f+".gz","rt").read().splitlines(); F={}; pv={}
    for i,l in enumerate(L):
        m=re.match(r" DEBUG\|\s+(\d+)\s+([xyz])\s+(\S+)\s+(\S+)\s+\S+\s+\S+$",l)
        if m: F[(int(m[1]),m[2])]=(float(m[3]),float(m[4]))
    return F
for rt in ("v14","master"):
    R={dx:parse(f"3d_{rt}_dx{dx}/run.out") for dx in ("0.001","0.002","0.004")}
    print("== 3D 4x4x1",rt,"analytic - FD for h = 0.001 0.002 0.004")
    for k in sorted(R["0.001"]):
        a=R["0.001"][k][1]; print(f"  F{k[0]}{k[1]} {a:+.8f} "+" ".join(f"{a-R[d][k][0]:+.1e}" for d in R))
