// The 資己人 logo. On page load scattered data points fly in, then each part of the logo pops into place
// (the parts are animated in site.css). Clicking the logo plays it again.
(() => {
  const mark = document.querySelector(".wordmark");
  const svg = mark?.querySelector("svg");
  const canvas = mark?.querySelector("canvas");
  const ctx = canvas?.getContext("2d");
  if (!ctx || !window.Path2D || matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  const { x: X, y: Y, width: W, height: H } = svg.viewBox.baseVal;
  // The canvas reaches past the logo on every side (same proportions in .wordmark canvas): in SVG units.
  const AREA = { x: X - W * .6, y: Y - H * .4, width: W * 2.2, height: H * 1.8 };
  const random = (from, to) => from + Math.random() * (to - from);
  const clamp = t => Math.min(1, Math.max(0, t));

  // Random places inside the speech bubble and the two characters: where the data points land.
  const homes = [];
  const target = (selector, colors, amount) => {
    const shape = new Path2D(svg.querySelector(selector).getAttribute("d"));
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    for (let tries = 0, found = 0; found < amount && tries < 6000; tries++) {
      const x = random(X, X + W);
      const y = random(Y, Y + H);
      if (!ctx.isPointInPath(shape, x, y)) continue;
      homes.push({ x, y, color: colors[found % colors.length] });
      found++;
    }
  };
  const few = innerWidth < 720 ? .6 : 1;
  target(".mark-bubble path", ["#7440f2", "#4f4ae9", "#3a58e8"], 170 * few);
  target(".mark-ji", ["#1e265c", "#1e265c", "#5bc3e4"], 90 * few);
  target(".mark-ren", ["#1e265c", "#1e265c", "#f6c04f"], 80 * few);

  let points = [];
  let started = 0;
  let frame = 0;

  function draw(now) {
    const seconds = (now - started) / 1000;
    ctx.clearRect(AREA.x, AREA.y, AREA.width, AREA.height);
    points = points.filter(p => seconds < p.delay + p.time + .25);
    for (const p of points) {
      const t = clamp((seconds - p.delay) / p.time);
      const k = 1 - t * t * (3 - 2 * t);
      const end = p.delay + p.time + .25;
      ctx.globalAlpha = clamp(seconds / .25) * clamp((end - seconds) / .25);
      ctx.fillStyle = p.home.color;
      ctx.beginPath();
      ctx.arc(p.home.x + (p.x - p.home.x) * k, p.home.y + (p.y - p.home.y) * k + Math.sin(t * Math.PI) * p.curve, p.radius, 0, 2 * Math.PI);
      ctx.fill();
    }
    // Nothing left to move: stop drawing until the next play.
    frame = points.length ? requestAnimationFrame(draw) : 0;
  }

  function play() {
    const box = canvas.getBoundingClientRect();
    if (!box.width) return;
    const scale = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(box.width * scale);
    canvas.height = Math.round(box.height * scale);
    const unit = canvas.width / AREA.width;
    ctx.setTransform(unit, 0, 0, unit, -AREA.x * unit, -AREA.y * unit);

    // Restart the CSS animations of the parts together with the points.
    mark.classList.remove("is-playing");
    void mark.offsetWidth;
    mark.classList.add("is-playing");
    started = performance.now();
    points = homes.map(home => ({
      home,
      x: random(AREA.x + 10, AREA.x + AREA.width - 10),
      y: random(AREA.y + 10, AREA.y + AREA.height - 10),
      radius: random(3, 8),
      curve: random(-70, 70),
      delay: (home.x - X) / W * .45 + random(0, .12),
      time: random(.45, .65),
    }));
    if (!frame) frame = requestAnimationFrame(draw);
  }

  mark.addEventListener("click", play);
  play();
})();

// The side robots look towards the mouse.
(() => {
  const robots = [...document.querySelectorAll(".bot")];
  if (!robots.length || !matchMedia("(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)").matches) return;
  let pointer = null;
  addEventListener("pointermove", event => {
    if (!pointer) {
      requestAnimationFrame(() => {
        for (const robot of robots) {
          const box = robot.getBoundingClientRect();
          if (!box.width) continue;
          const dx = pointer.x - (box.left + box.width / 2);
          const dy = pointer.y - (box.top + box.height * .22);
          const distance = Math.hypot(dx, dy) || 1;
          const reach = Math.min(1, distance / 200);
          // The right robot is drawn mirrored, so its horizontal direction flips.
          const side = robot.classList.contains("bot-right") ? -1 : 1;
          robot.style.setProperty("--look-x", `${dx / distance * reach * 15 * side}px`);
          robot.style.setProperty("--look-y", `${dy / distance * reach * 9}px`);
        }
        pointer = null;
      });
    }
    pointer = { x: event.clientX, y: event.clientY };
  }, { passive: true });
})();
