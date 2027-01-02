// Adds previous and next buttons and a counter under each .gallery
for (const gallery of document.querySelectorAll(".gallery")) {
  const slides = [...gallery.children];
  if (slides.length < 2) continue;

  // Where the arrows are going, until the scroll stops: a second quick click counts from there
  let goal = null;
  let timer;

  const button = (label, arrow, step) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = arrow;
    b.setAttribute("aria-label", label);
    b.addEventListener("click", () => {
      goal = Math.min(Math.max((goal ?? current()) + step, 0), slides.length - 1);
      gallery.scrollTo({ left: slides[goal].offsetLeft - slides[0].offsetLeft });
    });
    return b;
  };

  // The last slide can't reach the left edge, so the end of the scroll counts as the last slide
  const current = () => {
    if (gallery.scrollLeft + gallery.clientWidth >= gallery.scrollWidth - 2) return slides.length - 1;
    const distance = slides.map((s) => Math.abs(s.offsetLeft - slides[0].offsetLeft - gallery.scrollLeft));
    return distance.indexOf(Math.min(...distance));
  };

  const previous = button("Previous picture", "←", -1);
  const next = button("Next picture", "→", 1);
  const counter = document.createElement("span");
  const update = () => {
    const i = current();
    counter.textContent = `${i + 1} / ${slides.length}`;
    previous.disabled = i === 0;
    next.disabled = i === slides.length - 1;
  };

  const nav = document.createElement("div");
  nav.className = "gallery-nav";
  nav.append(previous, counter, next);
  gallery.after(nav);
  gallery.tabIndex = 0;
  gallery.setAttribute("role", "region");
  gallery.addEventListener("scroll", () => {
    update();
    clearTimeout(timer);
    timer = setTimeout(() => (goal = null), 150);
  }, { passive: true });
  addEventListener("resize", update);
  update();
}
