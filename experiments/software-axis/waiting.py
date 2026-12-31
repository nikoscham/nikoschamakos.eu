"""
Programs missing only on one processor of a pair, and how many of them depend on another missing program. Found after looking at the results, not planned.

Usage: python3 experiments/software-axis/waiting.py FOLDER experiments/software-axis/debian.json     FOLDER: the package lists of build-data.py
Writes result-waiting.json. Dependencies are those of the amd64 packages.
"""
import lzma,gzip,bz2,json,re,sys,concurrent.futures as cf,os,glob
d=json.load(open(sys.argv[2]));n=list(d["releases"]);on=lambda a,p,i:d["in"][a][p]>>i&1
def job(a):
    rel,same,opp=a;i=n.index(rel);f=glob.glob(f"{sys.argv[1]}/{rel}-amd64.*")[0]
    op={"xz":lzma.open,"gz":gzip.open,"bz2":bz2.open}[f.rsplit(".",1)[1]]
    miss={q for p,q in enumerate(d["programs"]) if (on("i386",p,i)|on("amd64",p,i)) and on(same,p,i) and not on(opp,p,i)}
    back=sum(1 for p,q in enumerate(d["programs"]) if (on("i386",p,i)|on("amd64",p,i)) and on(opp,p,i) and not on(same,p,i))
    src={};deps={};cur={}
    def end():
        if cur:
            s=(cur.get("Source") or cur["Package"]).split()[0];src[cur["Package"]]=s
            if cur.get("Architecture")=="amd64":deps.setdefault(s,set()).update(re.split(r"[ (:|]",x.strip())[0] for x in re.split(r"[,|]",cur.get("Depends","")+","+cur.get("Pre-Depends","")) if x.strip())
    for l in op(f,"rt",errors="replace"):
        if l=="\n":end();cur={}
        elif l[0]!=" ":
            k,_,v=l.partition(": ")
            if k in("Package","Source","Architecture","Depends","Pre-Depends"):cur[k]=v.strip()
    end()
    par={s:{src.get(x) for x in deps.get(s,())}&miss-{s} for s in miss}
    def roots(s):
        seen=set();st=[s]
        while st:
            for t in par[st.pop()]:
                if t not in seen:seen.add(t);st.append(t)
        return seen-{s}
    anc={s:roots(s) for s in miss};c={}
    for s in miss:
        for r in anc[s]:c[r]=c.get(r,0)+1
    return rel,opp,len(miss),back,sum(bool(v) for v in anc.values()),sorted(c.items(),key=lambda x:(-x[1],x[0]))[:4]
J=[(r,"mipsel","mips") for r in("etch","lenny","squeeze","wheezy","jessie","stretch","buster")]+[(r,"ppc64el","s390x") for r in("jessie","stretch","buster","bullseye","bookworm","trixie")]
with cf.ProcessPoolExecutor(2) as p:
    rows=[dict(zip(("release","opposite","onlyMissingThere","onlyMissingOnTwin","behindParent","parents"),r)) for r in p.map(job,J)]
for r in rows:print(*r.values())
json.dump(rows,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"result-waiting.json"),"w"),separators=(",",":"))
