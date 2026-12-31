"""Draws moments of the beat from a case of heart3d.py. Run: pvpython --force-offscreen-rendering heart3d_draw.py CASE OUT.png TIME [TIME ...]"""
import sys
from paraview.simple import *
case, out, times = sys.argv[1], sys.argv[2], [float(t) for t in sys.argv[3:]]
paraview.simple._DisableFirstRenderCameraReset()
open(case + "/a.foam", "w").close()
r = OpenFOAMReader(FileName=case + "/a.foam"); r.CaseType = "Decomposed Case"; r.MeshRegions = ["internalMesh"]; r.CellArrays = ["U"]
r.UpdatePipelineInformation(); known = list(r.TimestepValues)
view = CreateView("RenderView"); view.ViewSize = [560, 1000]; view.OrientationAxesVisibility = 0; view.UseColorPaletteForBackground = 0
view.Background = [1.0, 0.992, 0.976]; view.CameraParallelProjection = 1; view.CameraPosition = [0, -1, -0.027]; view.CameraFocalPoint = [0, 0, -0.027]
view.CameraViewUp = [0, 0, 1]; view.CameraParallelScale = 0.112
pt = CellDatatoPointData(Input=r); cut = Slice(Input=pt); cut.SliceType.Origin = [0, 0, 0]; cut.SliceType.Normal = [0, 1, 0]
d = Show(cut, view); ColorBy(d, ("POINTS", "U", "Magnitude")); lut = GetColorTransferFunction("U"); d.SetScalarBarVisibility(view, False)
lut.RGBPoints = [0, 0.96, 0.94, 0.89, 0.15, 0.98, 0.75, 0.55, 0.5, 0.85, 0.30, 0.10, 1.2, 0.40, 0.05, 0.05]; lut.ColorSpace = "RGB"
skin = ExtractSurface(Input=r); half = Clip(Input=skin); half.ClipType.Origin = [0, 0.0005, 0]; half.ClipType.Normal = [0, -1, 0]
h = Show(half, view); ColorBy(h, None); h.DiffuseColor = [0.76, 0.25, 0.05]; h.Opacity = 0.12
g = Glyph(Input=cut, GlyphType="Arrow"); g.OrientationArray = ["POINTS", "U"]; g.ScaleArray = ["POINTS", "No scale array"]; g.ScaleFactor = 0.011
g.GlyphMode = "Uniform Spatial Distribution (Bounds Based)"; g.MaximumNumberOfSamplePoints = 420
k = Show(g, view); ColorBy(k, None); k.DiffuseColor = [0.12, 0.14, 0.16]; k.Opacity = 0.65
for i, t in enumerate(times):
    t = min(known, key=lambda x: abs(x - t)); view.ViewTime = t; Render(view)
    SaveScreenshot(out.replace(".png", f"-{i}.png"), view, ImageResolution=[560, 1000]); print(i, t)
