"""
Build debian.json, next to this script: which Debian source packages have a package built for which processor, by release.

Usage: python3 experiments/software-axis/build-data.py FOLDER    Downloads about 400 MB of package lists into FOLDER, unless they are there.
"""
import bz2, concurrent.futures as cf, gzip, json, lzma, os, re, sys, urllib.error, urllib.request
raw = sys.argv[1]; os.makedirs(raw, exist_ok=True)
OLD, NEW = "http://archive.debian.org/debian/dists", "https://deb.debian.org/debian/dists"
RELEASES = {"sarge": 2005, "etch": 2007, "lenny": 2009, "squeeze": 2011, "wheezy": 2013, "jessie": 2015, "stretch": 2017, "buster": 2019, "bullseye": 2021, "bookworm": 2023, "trixie": 2025}
ARCH = ["i386", "amd64", "mips", "mipsel", "s390x", "ppc64el", "arm64"]
def lists(r): # for each processor the listed files, smallest format first
    base = NEW if r in ("bookworm", "trixie") else OLD
    t = urllib.request.urlopen(f"{base}/{r}/Release", timeout=60).read().decode()
    size = {(m[2], m[3]): int(m[1]) for m in re.finditer(r"^ [0-9a-f]{32}\s+(\d+)\s+main/binary-(\w+)/Packages\.(xz|bz2|gz)$", t, re.M)}
    return [(r, a, [(f"{base}/{r}/main/binary-{a}/Packages.{e}", f"{raw}/{r}-{a}.{e}", size[a, e]) for e in ("xz", "bz2", "gz") if (a, e) in size]) for a in ARCH if any(k[0] == a for k in size)]
def fetch(job): # some formats are listed but gone from the archive
    r, a, files = job
    for url, path, size in files:
        if not (os.path.exists(path) and os.path.getsize(path) == size):
            try: urllib.request.urlretrieve(url, path)
            except urllib.error.HTTPError: continue
        if os.path.getsize(path) == size: return path, r, a
    raise SystemExit(f"no list for {r} {a}")
def programs(job):
    path, r, a = job
    opener = {"xz": lzma.open, "gz": gzip.open, "bz2": bz2.open}[path.rsplit(".", 1)[1]]
    out, name, source, arch = set(), None, None, None
    with opener(path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            if line == "\n":
                if arch == a: out.add(source or name)
                name = source = arch = None
            elif line.startswith("Package: "): name = line[9:].strip()
            elif line.startswith("Source: "): source = line[8:].split()[0]
            elif line.startswith("Architecture: "): arch = line[14:].strip()
    if name and arch == a: out.add(source or name)
    return r, a, sorted(out)
if __name__ == "__main__":
    jobs = [j for r in RELEASES for j in lists(r)]
    with cf.ThreadPoolExecutor(4) as pool: jobs = list(pool.map(fetch, jobs))
    with cf.ProcessPoolExecutor(3) as pool: found = list(pool.map(programs, jobs))
    names = sorted({n for _, _, s in found for n in s}); index = {n: i for i, n in enumerate(names)}
    mask = {a: [0] * len(names) for a in ARCH}
    for r, a, s in found:
        bit = 1 << list(RELEASES).index(r)
        for n in s: mask[a][index[n]] |= bit
    out = os.path.dirname(os.path.abspath(__file__))
    json.dump({"note": "bit i of a mask is set if the program has a package built for the processor in release i", "releases": RELEASES, "lists": [[r, a] for r, a, _ in found], "programs": names, "in": mask}, open(f"{out}/debian.json", "w"), separators=(",", ":"))
    print(len(found), "lists", len(names), "programs")
