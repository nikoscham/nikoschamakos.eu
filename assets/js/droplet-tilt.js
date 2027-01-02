// The tilt slider of the droplet post. It takes the place of the picture in figure#tilt, which stays if anything fails.
// The shapes come from experiments/droplet/slider.mjs
const figure = document.getElementById("tilt");
const picture = figure.querySelector("img");
const svg = (name, attributes = {}) => {
  const node = document.createElementNS("http://www.w3.org/2000/svg", name);
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
  return node;
};
const html = (name, className, text = "") => Object.assign(document.createElement(name), { className, textContent: text });

fetch(figure.dataset.shapes)
  .then((response) => (response.ok ? response.json() : Promise.reject(new Error(response.status))))
  .then(({ unit, step, pillars, air, sunk }) => {
    // The leaf: a row of pillars with round corners, much longer than the view. y goes down in the picture
    const { period, width, height, round } = Object.fromEntries(Object.entries(pillars).map(([k, v]) => [k, v * unit]));
    let leaf = `M${-20.5 * period} ${3 * unit}V${height}`;
    for (let i = -20; i <= 20; i++) {
      const l = i * period - width / 2, r = l + width;
      leaf += `H${l}V${round}Q${l} 0 ${l + round} 0H${r - round}Q${r} 0 ${r} ${round}V${height}`;
    }
    leaf += `H${20.5 * period}V${3 * unit}Z`;

    const makePanel = (name, { letsGo, frames }) => {
      const size = 1.8 * unit, view = svg("svg", { viewBox: `${-size} ${-size} ${2 * size} ${2 * size}`, "aria-hidden": "true" });
      const world = svg("g"), water = svg("path", { class: "water" });
      world.append(svg("path", { class: "leaf", d: leaf }), water);
      view.append(world);
      const status = html("span", "tilt-status"), panel = html("div", "tilt-panel");
      panel.append(view, html("strong", "", name), status);
      const centers = frames.map((points) => {
        let area = 0, x = 0, y = 0;
        for (let i = 0; i < points.length; i += 2) {
          const j = (i + 2) % points.length, k = points[i] * points[j + 1] - points[j] * points[i + 1];
          area += 3 * k; x += k * (points[i] + points[j]); y += k * (points[i + 1] + points[j + 1]);
        }
        return [x / area, y / area];
      });
      const paths = frames.map((points) => {
        let d = "";
        for (let i = 0; i < points.length; i += 2) d += `${i ? "L" : "M"}${points[i]} ${-points[i + 1]}`;
        return `${d}Z`;
      });
      return {
        panel,
        show(degrees) {
          const gone = letsGo !== null && degrees >= letsGo, frame = Math.min(degrees / step, frames.length - 1);
          const [x, y] = centers[frame];
          // The droplet stays in the middle, and the leaf turns around it
          world.setAttribute("transform", `rotate(${degrees}) translate(${-x} ${y})`);
          water.setAttribute("d", paths[frame]);
          water.classList.toggle("gone", gone);
          status.textContent = gone ? "it's gone" : "it holds";
          return `${name}: ${status.textContent}`;
        },
      };
    };
    const panels = [makePanel("On air", air), makePanel("Sunk", sunk)];

    const row = html("div", "tilt-panels"), control = html("label", "tilt-control"), number = html("output", "");
    row.append(...panels.map(({ panel }) => panel));
    const slider = Object.assign(document.createElement("input"), { type: "range", min: 0, max: 90, step, value: 0 });
    control.append(html("span", "", "Tilt"), slider, number);
    const update = () => {
      const degrees = Number(slider.value);
      number.textContent = `${degrees}°`;
      slider.setAttribute("aria-valuetext", [`${degrees} degrees`, ...panels.map((p) => p.show(degrees))].join(", "));
    };
    slider.addEventListener("input", update);
    update();
    picture.replaceWith(row, control);
  })
  .catch((error) => console.error("The tilt slider did not start:", error));
