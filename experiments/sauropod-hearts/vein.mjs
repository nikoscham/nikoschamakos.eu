// The flow along a straight pipe of any section, with FEAScript: -div(grad w) = 1 inside and w = 0 on the wall.
// It is the equation of heat conduction, with the speed of the blood in the place of the temperature.
// Called by vein.py: reads a list of quarter sections from stdin, writes the speed at the nodes.
import { readFileSync } from "node:fs";
console.log = () => {}; // only the result goes to stdout
const { FEAScriptModel } = await import(process.env.FEASCRIPT || "feascript");

const out = JSON.parse(readFileSync(0, "utf8")).map(({ wall, size }) => {
  // wall: the points from the middle (or the point of contact) to the tip, which is on y = 0
  const [first, last] = [wall[0], wall.at(-1)];
  const boundaries = [{ name: "wall", to: wall.slice(1) }];
  if (first[1] > 0) {
    if (first[0] > 0) boundaries.push({ name: "axis", to: [first[0], 0] }, { name: "wall" }); // the end of the contact
    else boundaries.push({ name: "axis", to: [0, 0] }, { name: "axis" });
  } else boundaries.push({ name: "axis" });
  const model = new FEAScriptModel();
  model.setModelConfig("heatConduction", { coefficientFunctions: { thermalConductivity: 1, heatSource: 1 } });
  model.setGeometry({ shape: { start: first, boundaries } });
  model.setMeshConfig({ elements: "triangles", elementOrder: "quadratic", size });
  model.addBoundaryCondition("wall", { type: "constantTemperature", temperature: 0 });
  model.addBoundaryCondition("axis", { type: "symmetry" });
  const { fields, mesh } = model.solve();
  return { x: [...mesh.nodes.x], y: [...mesh.nodes.y], w: [...fields.temperature], triangles: mesh.nodalNumbering };
});
process.stdout.write(JSON.stringify(out));
