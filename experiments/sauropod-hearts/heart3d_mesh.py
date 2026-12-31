"""Draws the mesh of a case of heart3d.py: from outside, cut open, and cut open when the heart is squeezed.
Run: pvpython --force-offscreen-rendering heart3d_mesh.py CASE OUT.png"""
import sys
from paraview.simple import *
case, out = sys.argv[1:3]
paraview.simple._DisableFirstRenderCameraReset()
rows = [[float(x) for x in l.split()] for l in open(case + "/volume.txt")]
beat, empty = rows[-1][0], min(rows, key=lambda r: r[1])[0]              # the end of the first beat is full again
open(case + "/a.foam", "w").close()
r = OpenFOAMReader(FileName=case + "/a.foam"); r.CaseType = "Decomposed Case"; r.MeshRegions = ["internalMesh"]; r.CellArrays = ["U"]
r.UpdatePipelineInformation(); known = list(r.TimestepValues); near = lambda t: min(known, key=lambda x: abs(x - t))
view = CreateView("RenderView"); view.ViewSize = [960, 1180]; view.OrientationAxesVisibility = 0; view.UseColorPaletteForBackground = 0
view.Background = [1.0, 0.992, 0.976]; view.CameraPosition = [0.24, -0.58, 0.31]; view.CameraFocalPoint = [0.0, 0, -0.036]
view.CameraViewUp = [0, 0, 1]; view.CameraViewAngle = 18; view.KeyLightIntensity = 0.8; view.FillLightKFRatio = 2.2
one = MergeBlocks(Input=r); one.MergePoints = 1
cut = Clip(Input=one); cut.ClipType.Origin = [0, 0, 0]; cut.ClipType.Normal = [-0.38, 0.92, 0]; cut.Invert = 0; cut.Crinkleclip = 1   # whole cells, not cut ones
half = ExtractSurface(Input=cut); all_ = ExtractSurface(Input=one)
for i, (shape, t, color) in enumerate(((all_, beat, [0.88, 0.60, 0.56]), (half, beat, [0.95, 0.80, 0.62]), (half, empty, [0.95, 0.80, 0.62]))):
    view.ViewTime = near(t); d = Show(shape, view); ColorBy(d, None); d.SetRepresentationType("Surface With Edges")
    d.DiffuseColor = d.AmbientColor = color; d.EdgeColor = [0.30, 0.16, 0.14]; d.LineWidth = 1.2; d.Ambient = 0.2; d.Interpolation = "Flat"
    Render(view); SaveScreenshot(out.replace(".png", f"-{i}.png"), view, ImageResolution=[960, 1180]); Hide(shape, view); print(i, view.ViewTime)
