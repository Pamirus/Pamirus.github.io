// The small interface on the first screen: a simulated motor, the controller that keeps its speed,
// and the chart that shows both. No real device is behind it. A pointer shows how it works until a
// visitor takes over.
{
  const panel = document.querySelector('.panel');
  const el = name => panel.querySelector(`[data-is="${name}"]`);
  const [speed, load, power, plot, log] = ['speed', 'load', 'power', 'plot', 'log'].map(el);
  const lang = document.documentElement.lang, words = panel.dataset;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const count = new Intl.NumberFormat(lang), one = new Intl.NumberFormat(lang, { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  const share = new Intl.NumberFormat(lang, { style: 'percent' }), hours = new Intl.DateTimeFormat(lang, { timeStyle: 'medium' });

  // ── The motor and its controller ──────────────────────────────────────
  const STEP = 1 / 50, SPAN = 12, TOP = 3200;          // seconds, seconds on the chart, rpm at its top
  const motor = { rpm: 0, sum: 0, on: true, target: 1000, load: .2 };
  let clock = 0, trace = [], since = null, steady = 0, owed = 0;   // owed: time gone by that is not a whole step yet

  function step() {
    clock += STEP;
    const wanted = motor.on ? motor.target : 0, error = wanted - motor.rpm;
    // A PI controller. It stops adding up while the motor already gives all it has.
    const ask = error * .00036 + motor.sum, drive = Math.min(1, Math.max(0, ask));
    if (drive === ask || error * (ask - drive) < 0) motor.sum += error * .0016 * STEP;
    motor.rpm = Math.max(0, motor.rpm + (4000 * drive - motor.rpm - 1200 * motor.load * Math.min(1, motor.rpm / 200)) / .8 * STEP);
    const seen = Math.max(0, motor.rpm + (motor.rpm > 40 ? 5 * Math.sin(clock * 31) + 4 * Math.sin(clock * 47) : 0));
    trace.push({ at: clock, seen, wanted });
    while (trace[0].at < clock - SPAN - STEP) trace.shift();
    steady = Math.abs(error) < Math.max(25, wanted * .015) ? steady + STEP : 0;
    if (since !== null && steady > .5) {
      if (motor.on) report(words.reached.replace('{n}', one.format(clock - steady - since)));
      since = null;
    }
  }
  const run = seconds => { for (let i = Math.round(seconds / STEP); i > 0; i -= 1) step(); };

  // ── The list of events ────────────────────────────────────────────────
  const began = Date.now();
  let live = false;
  function report(what) {
    const row = document.createElement('li'), time = document.createElement('time');
    time.textContent = hours.format(live ? Date.now() : began + (clock - SPAN) * 1000);
    row.append(time, ` ${what}`);
    log.prepend(row);
    while (log.children.length > 3) log.lastChild.remove();
  }

  // ── The chart ─────────────────────────────────────────────────────────
  const pen = plot.getContext('2d');
  let ink;                                               // The chart's colours: home.css has them, light and dark.
  const mix = () => { const css = getComputedStyle(document.documentElement), of = name => css.getPropertyValue(`--plot-${name}`).trim(); ink = { grid: of('grid'), words: of('ink'), line: of('line') }; };
  mix();
  function draw() {
    const w = plot.clientWidth, h = plot.clientHeight, sharp = Math.min(2, devicePixelRatio || 1);
    if (!w) return;
    if (plot.width !== Math.round(w * sharp) || plot.height !== Math.round(h * sharp)) { plot.width = Math.round(w * sharp); plot.height = Math.round(h * sharp); }
    const left = 46, right = w - 16, top = 34, bottom = h - 16;
    const x = at => right + (at - clock - owed) * (right - left) / SPAN, y = rpm => bottom - rpm * (bottom - top) / TOP;
    pen.setTransform(sharp, 0, 0, sharp, 0, 0);
    pen.clearRect(0, 0, w, h);
    pen.lineWidth = 1; pen.strokeStyle = ink.grid; pen.fillStyle = ink.words;
    pen.font = '500 12.5px Barlow, sans-serif'; pen.textAlign = 'right'; pen.textBaseline = 'middle';
    pen.beginPath();
    for (let rpm = 0; rpm <= 3000; rpm += 1000) { pen.moveTo(left, Math.round(y(rpm)) + .5); pen.lineTo(right, Math.round(y(rpm)) + .5); pen.fillText(count.format(rpm), left - 8, y(rpm)); }
    for (let at = Math.ceil((clock - SPAN) / 2) * 2; at <= clock; at += 2) if (x(at) > left) { pen.moveTo(x(at), top); pen.lineTo(x(at), bottom); }
    pen.stroke();
    const line = key => { pen.beginPath(); for (const point of trace) if (x(point.at) >= left) pen.lineTo(x(point.at), y(point[key])); };
    line('wanted'); pen.setLineDash([5, 5]); pen.lineWidth = 1.8; pen.strokeStyle = ink.words; pen.stroke(); pen.setLineDash([]);
    line('seen'); pen.lineJoin = 'round'; pen.lineWidth = 3; pen.strokeStyle = ink.line; pen.stroke();
    const last = trace[trace.length - 1];
    pen.beginPath(); pen.arc(right, y(last.seen), 5, 0, 7); pen.fillStyle = ink.line; pen.fill();
    el('rpm').textContent = count.format(Math.round(last.seen / 10) * 10);
  }

  let frame = 0, last = 0, seen = false;
  function watch() {
    cancelAnimationFrame(frame); last = 0; owed = 0; frame = 0;
    if (seen && !calm) frame = requestAnimationFrame(tick);
  }

  // ── The controls ──────────────────────────────────────────────────────
  const WIRES = { speed: ['QSlider::valueChanged', 'Motor::setTarget'], load: ['QSlider::valueChanged', 'Motor::setLoad'], power: ['QPushButton::toggled', 'Motor::setRunning'] };
  let glow, told;
  /** Shows the connection that has just been used. */
  function wire(name) {
    el('from').textContent = name; el('signal').textContent = WIRES[name][0]; el('slot').textContent = WIRES[name][1];
    panel.classList.add('sent'); clearTimeout(glow); glow = setTimeout(() => panel.classList.remove('sent'), 1100);
  }
  function show() {
    speed.style.setProperty('--v', speed.value / speed.max); load.style.setProperty('--v', load.value / load.max);
    el('speed-value').textContent = count.format(speed.value); el('load-value').textContent = share.format(load.value / 100);
    speed.setAttribute('aria-valuetext', `${count.format(speed.value)} ${words.unit}`); load.setAttribute('aria-valuetext', share.format(load.value / 100));
  }
  function changed(name) {
    motor.target = +speed.value; motor.load = load.value / 100;
    show(); wire(name); clearTimeout(told);
    if (name === 'speed') { since = clock; steady = 0; }
    told = setTimeout(() => {
      report(name === 'speed' ? words.aimed.replace('{n}', count.format(speed.value)) : words.loaded.replace('{n}', share.format(load.value / 100)));
      if (calm) { run(5); draw(); }
    }, calm ? 120 : 260);
  }
  function toggle() {
    motor.on = !motor.on; motor.sum = motor.on ? motor.sum : 0; since = motor.on ? clock : null; steady = 0; watch();
    power.textContent = motor.on ? words.stop : words.start;
    el('status').textContent = motor.on ? words.status : words.halted; panel.classList.toggle('halted', !motor.on);
    report(motor.on ? words.started : words.stopped); wire('power');
    if (calm) { run(5); draw(); }
  }
  speed.addEventListener('input', () => changed('speed'));
  load.addEventListener('input', () => changed('load'));
  power.addEventListener('click', toggle);

  // What the chart shows when the page opens: the motor on its way from one speed to the next.
  run(8); motor.target = +speed.value; since = clock; steady = 0; clock = SPAN - 7;
  trace = trace.map((point, i) => ({ ...point, at: clock - (trace.length - 1 - i) * STEP }));
  since = clock; report(words.aimed.replace('{n}', count.format(motor.target))); run(7);
  live = true; show(); draw();
  document.fonts?.ready.then(draw);

  // ── Moving ────────────────────────────────────────────────────────────
  // Only while it is on the screen, and not once the motor has been stopped and stands still.
  const tick = now => {
    if (last) owed += Math.min(.1, Math.max(0, now - last) / 1000);
    for (; owed >= STEP; owed -= STEP) step();
    last = now; draw(); frame = motor.on || steady < 1 ? requestAnimationFrame(tick) : 0;
  };
  new ResizeObserver(draw).observe(plot);
  const recolour = () => { mix(); draw(); };
  new MutationObserver(recolour).observe(document.documentElement, { attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', recolour);

  // Someone at the controls: the pointer keeps away until they have been gone for a while.
  let inside = false, touched = -1e9;
  const here = e => { if (e.isTrusted) { touched = performance.now(); panel.classList.remove('shown'); } };
  for (const kind of ['pointerdown', 'keydown', 'input', 'focusin']) panel.addEventListener(kind, here);
  panel.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { inside = true; here(e); } });
  panel.addEventListener('pointerleave', e => { inside = false; here(e); });
  const free = () => seen && motor.on && !document.hidden && !inside && performance.now() - touched > 9000 && !panel.contains(document.activeElement);

  if (!calm) {
    new IntersectionObserver(([it]) => { seen = it.isIntersecting; watch(); }).observe(panel);
    const ghost = panel.querySelector('.ghost'), wait = ms => new Promise(ok => setTimeout(ok, ms));
    const put = (input, ease) => {
      const box = input.getBoundingClientRect(), all = panel.getBoundingClientRect(), knob = 20;
      ghost.style.transition = ease ? 'transform .9s cubic-bezier(.5, 0, .2, 1), opacity .3s' : 'opacity .3s';
      ghost.style.transform = `translate(${box.left - all.left + knob / 2 + (box.width - knob) * input.value / input.max - 3}px, ${box.top - all.top + box.height / 2 - 2}px)`;
    };
    const demo = async () => {
      await wait(2600);
      const moves = [[speed, 2600], [load, 70], [speed, 1200], [load, 20], [speed, 1800]];
      for (const [input, goal] of [...moves, ...moves]) {
        while (!free()) await wait(400);
        panel.classList.add('shown'); put(input, true); await wait(1050);
        const from = +input.value, began = performance.now(), widget = input.closest('.w');
        widget.classList.add('on');
        for (let part = 0; part < 1;) {
          await new Promise(requestAnimationFrame);
          if (!free()) break;
          part = Math.min(1, (performance.now() - began) / 900);
          const next = Math.round((from + (goal - from) * (part < .5 ? 2 * part * part : 1 - 2 * (1 - part) ** 2)) / input.step) * input.step;
          if (next !== +input.value) { input.value = next; changed(input.id); }
          put(input, false);
        }
        await wait(500); widget.classList.remove('on');
        for (let i = 0; i < 10 && free(); i += 1) await wait(450);
      }
      panel.classList.remove('shown');
    };
    demo();
  }
}
