// The lines along the foot of the first screen: one motor answering the same step of its target,
// tuned in 72 ways, from restless (blue) to calm (coral). They never pass behind words: the level part
// runs in the room kept under them (.first in home.css), and the rise starts to the right of the note.
{
  const hero = document.querySelector('.hero'), [note, code, win] = ['.hint', '.code', '.win'].map(s => hero.querySelector(s));
  const page = document.createElement('canvas'), pen = page.getContext('2d');
  const MANY = 72, INKS = [[44, 84, 244], [74, 176, 255], [255, 146, 172], [255, 98, 60]];
  page.className = 'signal'; page.setAttribute('aria-hidden', 'true'); hero.prepend(page);

  function draw() {
    const all = hero.getBoundingClientRect(), w = all.width, h = all.height, sharp = Math.min(2, devicePixelRatio || 1);
    const of = el => { const r = el.getBoundingClientRect(); return { left: r.left - all.left, right: r.right - all.left, top: r.top - all.top }; };
    const words = of(note), box = of(code), start = Math.max(words.right + 22, box.left > words.right ? box.left + 10 : 0);
    page.width = Math.round(w * sharp); page.height = Math.round(h * sharp);
    pen.setTransform(sharp, 0, 0, sharp, 0, 0); pen.lineWidth = 1.7; pen.globalAlpha = .88;
    const high = h - 96 - of(win).top - 40;                // How far the most restless line may shoot up: it stays behind the window.
    for (let i = 0; i < MANY; i += 1) {
      const t = i / (MANY - 1), k = Math.min(2, Math.floor(t * 3)), part = t * 3 - k;
      const damping = .36 + .4 * t, speed = 3.4 - 1.2 * t, turn = speed * Math.sqrt(1 - damping ** 2), rise = high / 1.31 * (1 - .68 * t);
      pen.strokeStyle = `rgb(${INKS[k].map((from, n) => Math.round(from + (INKS[k + 1][n] - from) * part))})`;
      pen.beginPath();
      for (let x = -8; x <= w + 8; x += x < start - 8 ? 16 : 4) {
        const u = Math.max(0, (x - start) / 150);
        const answer = 1 - Math.exp(-damping * speed * u) * (Math.cos(turn * u) + damping * speed / turn * Math.sin(turn * u));
        pen.lineTo(x, h - 94 + t * 74 + 6 * Math.sin((x - start) / 210 + t * 1.6) - answer * rise);
      }
      pen.stroke();
    }
  }
  new ResizeObserver(draw).observe(hero);
  document.fonts?.ready.then(draw);
}
