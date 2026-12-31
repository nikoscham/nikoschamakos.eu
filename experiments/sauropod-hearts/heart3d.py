"""The second heart in 3D, with OpenFOAM: an egg that squeezes, with one pipe in and one pipe out. Writes an OpenFOAM case.
The volume of the egg follows the beat of the circuit. The valves are ideal: the inlet lets blood in only when the egg grows,
and when it shrinks the blood can leave only from the outlet. There are no leaflets.
Run: heart3d.py result-beat.json CASE CELL_MM STEPS_PER_BEAT BEATS PROCESSORS. README.md has the rest of the commands."""
import json, math, os, re, subprocess, sys
import numpy as np

A, C = 0.049, 0.1348                   # the egg when full: radius of the flat top and depth, m (678 mL)
IN = dict(x=-0.0215, r=0.021, h=0.04)  # the pipes on the flat top
OUT = dict(x=0.023, r=0.017, h=0.08)
RHO, NU = 1055.0, 0.004 / 1055


def head(cls, name): return "FoamFile{version 2.0;format ascii;class %s;object %s;}\n" % (cls, name)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f: f.write(text)


def sh(case, cmd, log):
    with open(f"{case}/{log}", "w") as f: r = subprocess.run(cmd, shell=True, cwd=case, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode: raise SystemExit(f"{cmd} failed, see {case}/{log}")


def mesh(case, mm):
    write(f"{case}/system/controlDict", head("dictionary", "controlDict") + "startTime 0;endTime 1;deltaT 1;writeInterval 1;")
    for f in ("fvSchemes", "fvSolution"): write(f"{case}/system/{f}", head("dictionary", f))
    write(f"{case}/heart.geo", f"""SetFactory("OpenCASCADE");
Sphere(1) = {{0,0,0,1,-Pi/2,0}}; Dilate {{{{0,0,0}},{{{A},{A},{C}}}}} {{ Volume{{1}}; }}
Cylinder(2) = {{{IN['x']},0,0,0,0,{IN['h']},{IN['r']}}}; Cylinder(3) = {{{OUT['x']},0,0,0,0,{OUT['h']},{OUT['r']}}};
v() = BooleanUnion{{ Volume{{1}}; Delete; }}{{ Volume{{2,3}}; Delete; }};
e = 1e-4; b = 1;
in() = Surface In BoundingBox{{-b,-b,{IN['h']}-e,b,b,{IN['h']}+e}}; out() = Surface In BoundingBox{{-b,-b,{OUT['h']}-e,b,b,{OUT['h']}+e}};
top() = Surface In BoundingBox{{-b,-b,-e,b,b,e}}; low() = Surface In BoundingBox{{-b,-b,-b,b,b,e}}; low() -= top();
rest() = Surface{{:}}; rest() -= in(); rest() -= out(); rest() -= low();
Physical Surface("inlet") = in(); Physical Surface("outlet") = out(); Physical Surface("heart") = low(); Physical Surface("fixed") = rest();
Physical Volume("blood") = v();
Mesh.MeshSizeMin = {mm / 1000}; Mesh.MeshSizeMax = {mm / 1000}; Mesh.MshFileVersion = 2.2;
""")
    sh(case, "gmsh -3 heart.geo -o heart.msh", "log.gmsh"); sh(case, "gmshToFoam heart.msh", "log.gmshToFoam")
    p = f"{case}/constant/polyMesh/boundary"; s = open(p).read()
    s = re.sub(r"((?:heart|fixed)\s*\{\s*type\s+)patch", r"\1wall", s); open(p, "w").write(s)


def heart_wall(case):
    """The points of the wall that moves, and its triangles."""
    d = f"{case}/constant/polyMesh/"
    body = lambda f: open(d + f).read().split("// * * *", 1)[1]
    pts = np.array(re.findall(r"\(([-\d.e]+) ([-\d.e]+) ([-\d.e]+)\)", body("points")), float)
    faces = np.array(re.findall(r"3\((\d+) (\d+) (\d+)\)", body("faces")), int)
    m = re.search(r"heart\s*\{.*?nFaces\s+(\d+);.*?startFace\s+(\d+);", open(d + "boundary").read(), re.S)
    tri = faces[int(m[2]):int(m[2]) + int(m[1])]
    ids, inv = np.unique(tri, return_inverse=True)
    return pts[ids], inv.reshape(-1, 3)


def squeeze(x):
    """How each point of the wall moves: in, and a bit up. The rim, near the pipes, stays."""
    g = np.clip(-x[:, 2] / C / 0.35, 0, 1); g = g * g * (3 - 2 * g)
    return -np.column_stack((x[:, 0], x[:, 1], 0.4 * x[:, 2])) * g[:, None]


def volume(x, tri):
    a, b, c = x[tri[:, 0]], x[tri[:, 1]], x[tri[:, 2]]
    return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)


def beat(path, n):
    """The volume in m3 at n + 1 moments of a beat, smoothed over 20 ms, starting full."""
    c = np.array(json.load(open(path))["curve"]); T = 60 / (54 * 40 ** -0.25)
    t = np.arange(n) * T / n; v = np.interp(t, c[:, 0], c[:, 1])
    f = np.fft.rfft(v) * np.exp(-0.5 * (2 * math.pi * np.arange(n // 2 + 1) / T * 0.02) ** 2)
    v = np.fft.irfft(f, n); return T, np.append(v, v[0]) * 1e-6


def main(curve, case, mm, n, beats, procs):
    mesh(case, mm)
    x, tri = heart_wall(case); D = squeeze(x); v0 = volume(x, tri); T, v = beat(curve, n); v += v0 - v.max()
    cs = np.linspace(-0.05, 0.6, 400); vs = np.array([volume(x + c * D, tri) for c in cs])
    amount = np.interp(-v, -vs, cs); dt = T / n
    pts = "(\n" + "\n".join("(%.8g %.8g %.8g)" % tuple(q) for q in x) + "\n)\n"
    B = f"{case}/constant/boundaryData/heart"; write(f"{B}/points", pts)
    for b in range(beats):
        for i in range(n + 1 if b == beats - 1 else n):
            d = f"{B}/{b * T + i * dt:.6f}"; os.makedirs(d, exist_ok=True)
            if b: os.symlink(f"../{i % n * dt:.6f}/pointDisplacement", f"{d}/pointDisplacement")
            else: write(f"{d}/pointDisplacement", "(\n" + "\n".join("(%.8g %.8g %.8g)" % tuple(q) for q in amount[i] * D) + "\n)\n")
    q = np.maximum(np.diff(v) / dt, 0)                             # the flow in, during each step
    table = "".join(f"({b * T + (i + 1) * dt:.6f} {q[i]:.8g})" for b in range(beats) for i in range(n))
    w = lambda name, cls, dim, inner, bc: write(f"{case}/0/{name}", head(cls, name) + f"dimensions {dim};internalField uniform {inner};boundaryField{{{bc}}}")
    w("U", "volVectorField", "[0 1 -1 0 0 0 0]", "(0 0 0)", f"inlet{{type flowRateInletVelocity;volumetricFlowRate table ((0 0){table});value uniform (0 0 0);}}"
      "outlet{type pressureInletOutletVelocity;value uniform (0 0 0);}heart{type movingWallVelocity;value uniform (0 0 0);}fixed{type noSlip;}")
    # totalPressure: blood that comes back from the open end loses energy. With a fixed pressure its vortices grow and the run explodes
    w("p", "volScalarField", "[0 2 -2 0 0 0 0]", "0", "outlet{type totalPressure;p0 uniform 0;value uniform 0;}" + "".join(f"{b}{{type zeroGradient;}}" for b in ("inlet", "heart", "fixed")))
    w("pointDisplacement", "pointVectorField", "[0 1 0 0 0 0 0]", "(0 0 0)", "heart{type timeVaryingMappedFixedValue;mapMethod nearest;setAverage false;offset (0 0 0);value uniform (0 0 0);}"
      + "".join(f"{b}{{type fixedValue;value uniform (0 0 0);}}" for b in ("inlet", "outlet", "fixed")))
    write(f"{case}/constant/dynamicMeshDict", head("dictionary", "dynamicMeshDict") + "dynamicFvMesh dynamicMotionSolverFvMesh;motionSolverLibs (fvMotionSolvers);motionSolver displacementLaplacian;displacementLaplacianCoeffs{diffusivity inverseDistance (heart);}")
    write(f"{case}/constant/transportProperties", head("dictionary", "transportProperties") + f"transportModel Newtonian;nu {NU:.6g};")
    write(f"{case}/constant/turbulenceProperties", head("dictionary", "turbulenceProperties") + "simulationType laminar;")
    write(f"{case}/system/controlDict", head("dictionary", "controlDict") + f"application pimpleFoam;startFrom startTime;startTime 0;stopAt endTime;endTime {beats * T:.6f};deltaT {dt:.9g};"
          f"writeControl timeStep;writeInterval {n // 80};writePrecision 8;timePrecision 8;runTimeModifiable false;")
    write(f"{case}/system/fvSchemes", head("dictionary", "fvSchemes") + "ddtSchemes{default Euler;}gradSchemes{default cellLimited Gauss linear 1;}divSchemes{default none;div(phi,U) Gauss linearUpwind grad(U);"
          "div((nuEff*dev2(T(grad(U))))) Gauss linear;}laplacianSchemes{default Gauss linear limited 0.5;}interpolationSchemes{default linear;}snGradSchemes{default limited 0.5;}")
    gamg = "solver GAMG;smoother GaussSeidel;"
    write(f"{case}/system/fvSolution", head("dictionary", "fvSolution") + f'solvers{{"pcorr.*"{{{gamg}tolerance 1e-7;relTol 0.01;}}p{{{gamg}tolerance 1e-7;relTol 0.01;}}pFinal{{{gamg}tolerance 1e-7;relTol 0.001;}}'
          f'"U.*"{{solver PBiCGStab;preconditioner DILU;tolerance 1e-8;relTol 0;}}"cellDisplacement.*"{{{gamg}tolerance 1e-9;relTol 0.001;}}}}'
          "PIMPLE{momentumPredictor yes;nOuterCorrectors 2;nCorrectors 2;nNonOrthogonalCorrectors 1;correctPhi yes;}")
    write(f"{case}/system/decomposeParDict", head("dictionary", "decomposeParDict") + f"numberOfSubdomains {procs};method simple;simpleCoeffs{{n (1 1 {procs});delta 0.001;}}")
    np.savetxt(f"{case}/volume.txt", np.column_stack((np.arange(n + 1) * dt, v, np.append(0, np.diff(v) / dt))))
    sh(case, "checkMesh", "log.checkMesh")
    cells = re.search(r"cells:\s+(\d+)", open(f"{case}/log.checkMesh").read())[1]
    print(f"{cells} cells, {len(x)} wall points, {v0 * 1e6:.1f} mL full, {v.min() * 1e6:.1f} mL empty, squeeze {amount.max():.3f}, step {dt * 1000:.2f} ms")


if __name__ == "__main__":
    a = sys.argv; main(a[1], a[2], float(a[3]), int(a[4]), int(a[5]), int(a[6]))
