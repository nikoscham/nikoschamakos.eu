"""Draws moments of the beat from a case of heart3d.py, in 3D: the wall like glass, and the paths of the blood inside, from the speed at that moment.
Run: pvpython --force-offscreen-rendering heart3d_draw.py CASE OUT.png TIME [TIME ...]"""
import sys
from paraview.simple import *
case, out, times = sys.argv[1], sys.argv[2], [float(t) for t in sys.argv[3:]]
paraview.simple._DisableFirstRenderCameraReset()
open(case + "/a.foam", "w").close()
r = OpenFOAMReader(FileName=case + "/a.foam"); r.CaseType = "Decomposed Case"; r.MeshRegions = ["internalMesh"]; r.CellArrays = ["U"]
r.UpdatePipelineInformation(); known = list(r.TimestepValues)
view = CreateView("RenderView"); view.ViewSize = [720, 1180]; view.OrientationAxesVisibility = 0; view.UseColorPaletteForBackground = 0
view.Background = [1.0, 0.992, 0.976]; view.CameraPosition = [0.24, -0.58, 0.31]; view.CameraFocalPoint = [0.0, 0, -0.036]
view.CameraViewUp = [0, 0, 1]; view.CameraViewAngle = 18; view.DepthPeeling = 1; view.MaximumNumberOfPeels = 12; view.KeyLightIntensity = 0.72; view.FillLightKFRatio = 2.2; view.KeyLightWarmth = 0.55
one = MergeBlocks(Input=r); one.MergePoints = 1                         # the paths must cross from the part of one processor to the next
pt = CellDatatoPointData(Input=one)
# The wall, without the open ends of the two pipes: the far half solid, the near half like glass
w = OpenFOAMReader(FileName=case + "/a.foam"); w.CaseType = "Decomposed Case"; w.MeshRegions = ["patch/heart", "patch/fixed"]; w.CellArrays = []
skin = GenerateSurfaceNormals(Input=ExtractSurface(Input=MergeBlocks(Input=w))); skin.FeatureAngle = 40
def wall(side, color, opacity):
    h = Clip(Input=skin); h.ClipType.Origin = [0, 0, 0]; h.ClipType.Normal = [-0.38 * side, 0.92 * side, 0]; h.Invert = 1
    d = Show(h, view); ColorBy(d, None); d.DiffuseColor = d.AmbientColor = color; d.Opacity = opacity; d.Specular = 0.35; d.SpecularPower = 50; d.Ambient = 0.12
    return h
wall(-1, [0.88, 0.60, 0.56], 1.0); wall(1, [0.85, 0.55, 0.50], 0.13)
lut = GetColorTransferFunction("U"); lut.RGBPoints = [0, 0.45, 0.66, 0.80, 0.08, 0.85, 0.88, 0.86, 0.2, 1.0, 0.80, 0.42, 0.45, 0.95, 0.42, 0.10, 0.75, 0.75, 0.08, 0.06, 1.2, 0.42, 0.01, 0.04]; lut.ColorSpace = "RGB"
s = StreamTracer(Input=pt, SeedType="Point Cloud"); s.Vectors = ["POINTS", "U"]; s.IntegrationDirection = "BOTH"; s.MaximumStreamlineLength = 0.32
s.SeedType.Center = [0, 0, -0.05]; s.SeedType.Radius = 0.075; s.SeedType.NumberOfPoints = 130
tube = Tube(Input=s); tube.Radius = 0.0008; tube.NumberofSides = 10
d = Show(tube, view); ColorBy(d, ("POINTS", "U", "Magnitude")); d.SetScalarBarVisibility(view, False); d.Specular = 0.4; d.SpecularPower = 30; d.Ambient = 0.25
lut.RGBPoints = [0, 0.45, 0.66, 0.80, 0.08, 0.85, 0.88, 0.86, 0.2, 1.0, 0.80, 0.42, 0.45, 0.95, 0.42, 0.10, 0.75, 0.75, 0.08, 0.06, 1.2, 0.42, 0.01, 0.04]
tip = Glyph(Input=s, GlyphType="Cone"); tip.OrientationArray = ["POINTS", "U"]; tip.ScaleArray = ["POINTS", "No scale array"]; tip.ScaleFactor = 0.009
tip.GlyphType.Radius = 0.3; tip.GlyphType.Resolution = 16; tip.GlyphMode = "Uniform Spatial Distribution (Bounds Based)"; tip.MaximumNumberOfSamplePoints = 130
k = Show(tip, view); ColorBy(k, ("POINTS", "U", "Magnitude")); k.SetScalarBarVisibility(view, False); k.Ambient = 0.25; k.Specular = 0.3
lut.RGBPoints = [0, 0.45, 0.66, 0.80, 0.08, 0.85, 0.88, 0.86, 0.2, 1.0, 0.80, 0.42, 0.45, 0.95, 0.42, 0.10, 0.75, 0.75, 0.08, 0.06, 1.2, 0.42, 0.01, 0.04]
for i, t in enumerate(times):
    t = min(known, key=lambda x: abs(x - t)); view.ViewTime = t; Render(view)
    SaveScreenshot(out.replace(".png", f"-{i}.png"), view, ImageResolution=[720, 1180]); print(i, t)
