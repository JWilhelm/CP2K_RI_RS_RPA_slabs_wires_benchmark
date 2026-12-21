import re,sys,glob,os,gzip
def parse(f):
    L=gzip.open(f+'.gz','rt').read().splitlines() if os.path.exists(f+'.gz') else open(f).read().splitlines(); F={}; pv={}
    for i,l in enumerate(L):
        m=re.match(r" DEBUG\|\s+(\d+)\s+([xyz])\s+(\S+)\s+(\S+)\s+\S+\s+\S+$",l)
        if m: F[(int(m[1]),m[2])]=(float(m[3]),float(m[4]))
        for key in ("Numerical","Analytical"):
            if l.startswith(f" DEBUG| {key} pv_virial"):
                pv[key]=[[float(x) for x in L[i+k].split()[1:]] for k in (1,2,3)]
    return F,pv
for case in sorted({os.path.basename(d.rstrip('/')).rsplit("_dx",1)[0] for d in glob.glob("*_dx*/")}):
    F2,P2=parse(f"{case}_dx0.002/run.out"); F1,P1=parse(f"{case}_dx0.001/run.out")
    print(f"== {case}  (analytic - FD; FD h=0.002 / h=0.001 / Richardson)")
    for k in sorted(F1):
        a=F1[k][1]; r=(4*F1[k][0]-F2[k][0])/3
        print(f"  F{k[0]}{k[1]} {a:+.8f}  {a-F2[k][0]:+.1e} {a-F1[k][0]:+.1e} {a-r:+.1e}")
    if "Numerical" in P1:
        for i,j in ((0,0),(0,1),(1,1),(0,2),(2,2)):
            a=P1["Analytical"][i][j]; n1=P1["Numerical"][i][j]; n2=P2["Numerical"][i][j]; r=(4*n1-n2)/3
            if a==0 and n1==0: continue
            print(f"  pv{'xyz'[i]}{'xyz'[j]} {a:+.8f}  {a-n2:+.1e} {a-n1:+.1e} {a-r:+.1e}")
