// Station Shift admin page (D187): sign-in, the panels, the actions. All data comes from data.js (real or demo). Text is built with
// textContent only (player names are untrusted).
(function () {
  "use strict";
  const D = window.AdminData;
  const demo = new URLSearchParams(location.search).get("demo") === "1";
  const app = document.getElementById("app");
  const nf = new Intl.NumberFormat("tr-TR");
  const nf1 = new Intl.NumberFormat("tr-TR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  const dtf = new Intl.DateTimeFormat("tr-TR", { dateStyle: "medium", timeStyle: "short" });
  const df = new Intl.DateTimeFormat("tr-TR", { dateStyle: "medium" });
  const tf = new Intl.DateTimeFormat("tr-TR", { hour: "2-digit", minute: "2-digit" });
  const wf = new Intl.DateTimeFormat("tr-TR", { weekday: "short", hour: "2-digit", minute: "2-digit" });
  const pct = (v) => nf1.format(v) + "%";

  function h(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (k === "class") e.className = v;
      else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
      else if (v === true) e.setAttribute(k, "");
      else if (v !== false && v != null) e.setAttribute(k, v);
    }
    for (const kid of kids.flat()) if (kid != null && kid !== false) e.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
    return e;
  }
  const svgNS = "http://www.w3.org/2000/svg";
  function s(tag, attrs, text) {
    const e = document.createElementNS(svgNS, tag);
    for (const [k, v] of Object.entries(attrs || {})) e.setAttribute(k, v);
    if (text != null) e.textContent = text;
    return e;
  }
  function message(title, text) { app.replaceChildren(h("div", { class: "card msg" }, h("h2", {}, title), h("p", {}, text))); }
  function ago(iso) {
    if (!iso) return "—";
    const m = Math.round((Date.now() - Date.parse(iso)) / 60000);
    if (m < 1) return "az önce";
    if (m < 60) return nf.format(m) + " dk önce";
    if (m < 1440) return nf.format(Math.round(m / 60)) + " sa önce";
    return nf.format(Math.round(m / 1440)) + " gün önce";
  }
  function fmtUntil(iso) { return D.isPermanent(iso) ? "Kalıcı" : dtf.format(new Date(iso)); }

  let api = null, userId = null;
  const state = { query: "", sort: "seconds", desc: true, range: "24h" };

  // ---------- start ----------
  async function start() {
    if (demo) {
      document.getElementById("badge").hidden = false;
      document.getElementById("who").textContent = "Demo yönetici (örnek veri)";
      api = D.demoApi(D.makeDemo(Date.now()));
      return render();
    }
    const cfg = window.ADMIN_CONFIG || {};
    if (!cfg.url || !cfg.anonKey) {
      return message("Yapılandırılmadı", "Supabase projesi henüz bağlı değil (admin/config.js boş). Sayfayı örnek veriyle görmek için adresin sonuna ?demo=1 ekleyin.");
    }
    if (!window.supabase) return message("Yüklenemedi", "supabase-js dosyası açılamadı; bağlantıyı kontrol edin.");
    const sb = window.supabase.createClient(cfg.url, cfg.anonKey);
    document.getElementById("signout").hidden = true;
    document.getElementById("signout").addEventListener("click", async () => { await sb.auth.signOut(); location.href = location.pathname; });
    const { data } = await sb.auth.getSession();
    if (!data.session) {
      app.replaceChildren(h("div", { class: "card msg" }, h("h2", {}, "Yönetici girişi"), h("p", {}, "Devam etmek için Google ile giriş yapın."),
        h("button", { class: "btn primary", onclick: () => sb.auth.signInWithOAuth({ provider: "google", options: { redirectTo: location.origin + location.pathname } }) }, "Google ile giriş yap")));
      return;
    }
    const user = data.session.user;
    userId = user.id;
    document.getElementById("who").textContent = user.email || "";
    document.getElementById("signout").hidden = false;
    const { data: prof, error } = await sb.from("profiles").select("is_admin").eq("id", user.id).maybeSingle();
    if (error || !prof || !prof.is_admin) return message("Bu hesabın yönetici yetkisi yok", "");
    api = D.realApi(sb, user.id);
    render();
  }

  // ---------- panels ----------
  async function render() {
    const err = (e) => h("p", { class: "err" }, "Hata: " + e.message);
    app.replaceChildren(
      panel("today", "Bugün"), panel("ret", "Geri dönüş"), panel("play", "Oynama süresi"), panel("online", "Çevrimiçi"),
      panel("reports", "Şikâyetler"), panel("bans", "Yasaklar"), panel("feedback", "Geri bildirim"),
      h("section", { class: "card placeholder" }, h("h2", {}, "Satın alımlar ve reklamlar"), h("p", {}, "Ödemeler gelince")));
    const run = (id, fn) => fn().catch((e) => mount(id, err(e)));
    await Promise.all([run("today", drawToday), run("ret", drawRetention), run("play", drawPlay), run("online", drawOnline), run("reports", drawReports), run("bans", drawBans), run("feedback", drawFeedback)]);
  }
  function panel(id, title) { return h("section", { class: "card", id }, h("h2", {}, title), h("div", { class: "body" }, h("p", { class: "mute" }, "Yükleniyor…"))); }
  function mount(id, ...kids) { document.querySelector("#" + id + " .body").replaceChildren(...kids); }

  async function drawToday() {
    const t = await api.today();
    const tile = (n, label) => h("div", { class: "tile" }, h("b", {}, nf.format(n)), h("span", {}, label));
    mount("today", h("div", { class: "tiles" }, tile(t.activeToday, "Aktif bugün"), tile(t.activeMonth, "Aktif bu ay"), tile(t.newToday, "Yeni hesap bugün"),
      tile(t.new7, "Yeni hesap 7 gün"), tile(t.onlineNow, "Şu an çevrimiçi"), tile(t.peakToday, "Bugünkü zirve")),
      h("p", { class: "mute" }, "Günler ve aylar UTC'ye göre sayılır."));
  }

  async function drawRetention() {
    const rows = await api.retention();
    const tot = D.retentionTotals(rows);
    const cell = (c) => (c ? h("td", { class: "num" }, nf.format(c.n) + " (" + pct(c.pct) + ")") : h("td", { class: "num na" }, "—"));
    const sum = (k) => (tot[k] ? nf.format(tot[k].n) + "/" + nf.format(tot[k].of) + " (" + pct(tot[k].pct) + ")" : "—");
    mount("ret",
      h("p", { class: "mute" }, "Kayıt gününden tam 1, 7 ve 30 gün sonra tekrar oynayanlar. Son 30 gün. Toplam: D1 " + sum("d1") + " · D7 " + sum("d7") + " · D30 " + sum("d30")),
      h("div", { class: "scroll" }, h("table", {}, h("thead", {}, h("tr", {}, h("th", {}, "Kayıt günü"), h("th", { class: "num" }, "Kayıt"), h("th", { class: "num" }, "D1"), h("th", { class: "num" }, "D7"), h("th", { class: "num" }, "D30"))),
        h("tbody", {}, rows.map((r) => h("tr", {}, h("td", {}, df.format(new Date(r.day + "T00:00:00Z"))), h("td", { class: "num" }, nf.format(r.signups)), cell(r.d1), cell(r.d7), cell(r.d30)))))));
  }

  let playRows = [];
  async function drawPlay() { playRows = await api.playtime(); drawPlayTable(true); }
  function drawPlayTable(first) {
    const list = D.filterSortPlaytime(playRows, state.query, state.sort, state.desc);
    const th = (key, label, num) => h("th", { class: "sort" + (num ? " num" : ""), onclick: () => { state.desc = state.sort === key ? !state.desc : key !== "name"; state.sort = key; drawPlayTable(false); } },
      label + (state.sort === key ? (state.desc ? " ↓" : " ↑") : ""));
    const table = h("div", { class: "scroll", id: "playtable" }, h("table", {}, h("thead", {}, h("tr", {}, th("name", "Oyuncu"), th("hours", "Toplam saat", true), th("sessions", "Oturum", true), th("lastSeen", "Son görülme"))),
      h("tbody", {}, list.map((r) => h("tr", {}, h("td", {}, r.name), h("td", { class: "num" }, nf1.format(r.hours)), h("td", { class: "num" }, nf.format(r.sessions)),
        h("td", {}, r.lastSeen ? dtf.format(new Date(r.lastSeen)) + " · " + ago(r.lastSeen) : "—"))))));
    if (first) {
      const box = h("input", { type: "search", placeholder: "İsimle ara", "aria-label": "İsimle ara", value: state.query, oninput: (e) => { state.query = e.target.value; drawPlayTable(false); } });
      mount("play", h("div", { class: "row" }, box, h("span", { class: "mute", id: "playcount" })), table);
    } else document.getElementById("playtable").replaceWith(table);
    document.getElementById("playcount").textContent = nf.format(list.length) + " / " + nf.format(playRows.length) + " oyuncu";
  }

  async function drawOnline() {
    const data = await api.online(state.range);
    const btn = (r, label) => h("button", { class: "btn", "aria-pressed": String(state.range === r), onclick: () => { state.range = r; drawOnline(); } }, label);
    const tip = h("div", { class: "tip" }, data.unit === "hour" ? "Saatlik zirve; üzerine gelin." : "Dakika başına oyuncu; üzerine gelin.");
    mount("online", h("div", { class: "row" }, btn("24h", "24 saat"), btn("7d", "7 gün")), h("div", { class: "chart" }, lineChart(data, tip), tip));
  }

  // A light hand-drawn SVG line chart: gridlines, a few time labels, a hover readout.
  function lineChart(data, tip) {
    const W = 800, H = 240, L = 34, R = 10, T = 10, B = 24;
    const pts = data.points;
    const svg = s("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "Çevrimiçi oyuncu sayısı grafiği" });
    if (!pts.length) { svg.append(s("text", { x: W / 2, y: H / 2, "text-anchor": "middle", fill: "currentColor" }, "Veri yok")); return svg; }
    const t1 = pts[pts.length - 1].t, t0 = data.unit === "hour" ? t1 - 7 * D.DAY : t1 - D.DAY;
    const max = D.niceMax(Math.max(...pts.map((p) => p.players)));
    const x = (t) => L + ((t - t0) / (t1 - t0)) * (W - L - R);
    const y = (v) => T + (1 - v / max) * (H - T - B);
    for (let i = 0; i <= 4; i++) {
      const v = (max * i) / 4;
      svg.append(s("line", { x1: L, x2: W - R, y1: y(v), y2: y(v), stroke: "currentColor", "stroke-opacity": ".15" }));
      svg.append(s("text", { x: L - 5, y: y(v) + 4, "text-anchor": "end", "font-size": 11, fill: "currentColor", "fill-opacity": ".65" }, nf.format(Math.round(v * 10) / 10)));
    }
    const step = data.unit === "hour" ? D.DAY : 4 * 3600000;
    for (let t = Math.ceil(t0 / step) * step; t <= t1; t += step) {
      svg.append(s("text", { x: x(t), y: H - 6, "text-anchor": "middle", "font-size": 11, fill: "currentColor", "fill-opacity": ".65" }, (data.unit === "hour" ? df.format(new Date(t)) : tf.format(new Date(t)))));
    }
    // a gap longer than three steps breaks the line
    const gap = data.unit === "hour" ? 3 * 3600000 : 3 * 60000;
    let d = "";
    pts.forEach((p, i) => { d += (i === 0 || p.t - pts[i - 1].t > gap ? "M" : "L") + x(p.t).toFixed(1) + " " + y(p.players).toFixed(1); });
    svg.append(s("path", { d, fill: "none", stroke: "var(--acc)", "stroke-width": 1.6, "stroke-linejoin": "round" }));
    const mark = s("circle", { r: 4, fill: "var(--acc)", visibility: "hidden" });
    svg.append(mark);
    svg.addEventListener("pointermove", (ev) => {
      const r = svg.getBoundingClientRect();
      const t = t0 + (((ev.clientX - r.left) / r.width) * W - L) / (W - L - R) * (t1 - t0);
      let best = pts[0];
      for (const p of pts) if (Math.abs(p.t - t) < Math.abs(best.t - t)) best = p;
      mark.setAttribute("cx", x(best.t)); mark.setAttribute("cy", y(best.players)); mark.setAttribute("visibility", "visible");
      tip.textContent = wf.format(new Date(best.t)) + ": " + nf.format(best.players) + " oyuncu";
    });
    svg.addEventListener("pointerleave", () => mark.setAttribute("visibility", "hidden"));
    return svg;
  }

  async function drawReports() {
    const rows = await api.reports();
    const note = h("p", { class: "mute" }, "Hesaplar kapalıyken canlı komut yok.");
    if (!rows.length) return mount("reports", h("div", {}, h("p", { class: "mute" }, "Açık şikâyet yok."), note));
    const live = (r, action, label) => h("button", { class: "btn" + (action === "remove" ? " danger" : ""), disabled: r.adminAction === action && !r.actionDone, onclick: () => act(() => api.setAction(r.id, action)) }, label);
    mount("reports", h("div", {}, note, h("div", { class: "scroll" }, h("table", {}, h("thead", {}, h("tr", {}, h("th", {}, "Zaman"), h("th", {}, "Şikâyet eden"), h("th", {}, "Hedef"), h("th", {}, "Neden"), h("th", {}, "Sunucu"), h("th", {}, "Canlı komut"), h("th", {}, "İşlem"))),
      h("tbody", {}, rows.map((r) => h("tr", {},
        h("td", {}, dtf.format(new Date(r.created)), h("br"), h("span", { class: "mute" }, ago(r.created))),
        h("td", {}, r.reporterName || "Misafir"),
        h("td", {}, r.targetName || "Misafir", r.reportsOnTarget > 1 ? h("span", { class: "mute" }, " (" + nf.format(r.reportsOnTarget) + " şikâyet)") : null,
          r.targetBannedUntil && Date.parse(r.targetBannedUntil) > Date.now() ? h("span", { class: "err" }, " yasaklı") : null,
          r.repeat ? h("span", { class: "err" }, " tekrarlayan") : null),
        h("td", { class: "wrap" }, r.reason || "—"),
        h("td", {}, r.server || "—", h("br"), h("span", { class: "mute" }, "Otomatik: " + (D.AUTO_LABELS[r.autoAction] || "—")), h("br"), h("span", { class: "mute" }, nf.format(r.reporters) + " şikâyet eden")),
        h("td", {}, h("div", { class: "row" }, live(r, "remand", "Hücreye al (3 dk)"), live(r, "remove", "Vardiyadan çıkar"), live(r, "clear", "Geri al")),
          D.actionState(r).text ? h("span", { class: "mute" }, D.actionState(r).text) : null),
        h("td", {}, h("div", { class: "row" },
          r.target ? [h("button", { class: "btn danger", onclick: () => banDialog(r, 1) }, "1 gün"), h("button", { class: "btn danger", onclick: () => banDialog(r, 7) }, "7 gün"), h("button", { class: "btn danger", onclick: () => banDialog(r, 0) }, "Kalıcı")] : h("span", { class: "mute" }, "hesapsız"),
          h("button", { class: "btn", onclick: () => act(() => api.closeReport(r.id)) }, "Kapat"))))))))));
  }

  // D209: "Eğlenceli miydi? Adil miydi?" at the end of a shift: the share of thumbs up, last 7 days.
  async function drawFeedback() {
    const f = await api.feedback();
    if (!f.all.answers) return mount("feedback", h("p", { class: "mute" }, "Son 7 günde geri bildirim yok."));
    const cell = (q) => (q.pct == null ? h("td", { class: "num na" }, "—") : h("td", { class: "num" }, pct(q.pct) + " (" + nf.format(q.up) + "/" + nf.format(q.of) + ")"));
    const line = (label, g) => h("tr", {}, h("td", {}, label), h("td", { class: "num" }, nf.format(g.answers)), cell(g.fun), cell(g.fair));
    mount("feedback",
      h("p", { class: "mute" }, "Vardiya özetindeki iki başparmak: eğlenceli miydi, adil miydi. Son 7 gün, olumlu oyların payı."),
      h("div", { class: "scroll" }, h("table", {}, h("thead", {}, h("tr", {}, h("th", {}, ""), h("th", { class: "num" }, "Cevaplayan"), h("th", { class: "num" }, "Eğlenceli"), h("th", { class: "num" }, "Adil"))),
        h("tbody", {}, line("Tüm vardiyalar", f.all), line("Hikâye kartlı vardiyalar", f.story), line("Kart sahipleri", f.holders)))));
  }

  async function drawBans() {
    const rows = await api.bans();
    if (!rows.length) return mount("bans", h("p", { class: "mute" }, "Yürürlükte yasak yok."));
    mount("bans", h("div", { class: "scroll" }, h("table", {}, h("thead", {}, h("tr", {}, h("th", {}, "Oyuncu"), h("th", {}, "Bitiş"), h("th", {}, "Neden"), h("th", {}, ""))),
      h("tbody", {}, rows.map((r) => h("tr", {}, h("td", {}, r.name), h("td", {}, fmtUntil(r.until)), h("td", { class: "wrap" }, r.reason || "—"),
        h("td", {}, h("button", { class: "btn", onclick: () => { if (confirm(r.name + " için yasak kaldırılsın mı?")) act(() => api.lift(r.id)); } }, "Yasağı kaldır"))))))));
  }

  async function act(fn) {
    try { await fn(); } catch (e) { alert("Hata: " + e.message); }
    await Promise.all([drawReports(), drawBans(), drawToday()].map((p) => p.catch(() => {})));
  }

  function banDialog(r, days) {
    const dlg = document.getElementById("dlg");
    const reason = h("textarea", { rows: "3", required: true, placeholder: "Neden (zorunlu)" }, r.reason || "");
    const close = h("input", { type: "checkbox", checked: true });
    const label = days ? nf.format(days) + " gün" : "kalıcı";
    const form = h("form", { method: "dialog" }, h("h2", {}, r.targetName + " — " + label + " yasak"), reason,
      h("label", {}, close, " Şikâyeti de kapat"),
      h("div", { class: "row" }, h("button", { class: "btn", type: "button", onclick: () => dlg.close() }, "Vazgeç"), h("button", { class: "btn primary", type: "submit" }, "Yasakla")));
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const text = reason.value.trim();
      if (!text) { reason.focus(); return; }
      dlg.close();
      act(() => api.ban(r.target, days, text, close.checked ? r.id : null));
    });
    dlg.replaceChildren(form);
    dlg.showModal();
  }

  start().catch((e) => message("Hata", e.message));
})();
