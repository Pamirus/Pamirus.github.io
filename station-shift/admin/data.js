// Station Shift admin page (D187): the data layer. Two sources with one interface: the real one (supabase-js, every call goes through
// row-level security) and the demo one (sample data in memory, every action works on it). Pure helpers at the top are also run by node
// (tests: see docs/ADMIN.md). Days are UTC, as in the SQL views.
(function (root) {
  "use strict";

  const DAY = 86400000;
  const PERMANENT_YEAR = 9000; // the ban trigger writes 9999-12-31 for a ban for good

  // ---------- pure helpers ----------
  function utcDayStart(ms) { return Math.floor(ms / DAY) * DAY; }
  function dayStr(ms) { return new Date(ms).toISOString().slice(0, 10); }
  function monthStr(ms) { const d = new Date(ms); return dayStr(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), 1)); }
  function isPermanent(iso) { return !!iso && new Date(iso).getUTCFullYear() >= PERMANENT_YEAR; }

  // Retention rows as the view gives them, shaped for the table: the last 30 sign-up days, newest first. A day too recent to have had
  // its D1, D7 or D30 yet shows null (not 0 percent), because the view cannot tell "did not come back" from "not yet".
  function shapeRetention(rows, nowMs) {
    const today = utcDayStart(nowMs);
    const out = [];
    for (const r of rows) {
      const day = Date.parse(r.signup_day + "T00:00:00Z");
      const age = Math.round((today - day) / DAY);
      if (age < 0 || age > 29) continue;
      const cell = (n, count) => (age >= n && r.signups > 0 ? { n: count, pct: 100 * count / r.signups } : null);
      out.push({ day: r.signup_day, signups: r.signups, d1: cell(1, r.d1), d7: cell(7, r.d7), d30: cell(30, r.d30) });
    }
    out.sort((a, b) => (a.day < b.day ? 1 : -1));
    return out;
  }

  // Weighted return over the days that are old enough: {d1, d7, d30} each {n, of, pct} or null when no day qualifies.
  function retentionTotals(rows) {
    const t = {};
    for (const k of ["d1", "d7", "d30"]) {
      let n = 0, of = 0;
      for (const r of rows) if (r[k]) { n += r[k].n; of += r.signups; }
      t[k] = of > 0 ? { n, of, pct: 100 * n / of } : null;
    }
    return t;
  }

  function filterSortPlaytime(rows, query, sortKey, desc) {
    const q = (query || "").trim().toLocaleLowerCase("tr");
    const list = q ? rows.filter((r) => (r.name || "").toLocaleLowerCase("tr").includes(q)) : rows.slice();
    const dir = desc ? -1 : 1;
    list.sort((a, b) => {
      let x = a[sortKey], y = b[sortKey];
      if (sortKey === "name") return dir * String(x || "").localeCompare(String(y || ""), "tr");
      if (sortKey === "lastSeen") { x = x ? Date.parse(x) : 0; y = y ? Date.parse(y) : 0; }
      return dir * ((x || 0) - (y || 0));
    });
    return list;
  }

  // An axis maximum that is a round number.
  function niceMax(v) {
    if (v <= 4) return 4;
    const mag = Math.pow(10, Math.floor(Math.log10(v)));
    for (const m of [1, 2, 2.5, 5, 10]) if (m * mag >= v) return m * mag;
    return 10 * mag;
  }

  // D209: the summary's thumbs (table shift_feedback, migration 10). `rows` are {round_id, fun, fair, had_card, created} (fun and fair true, false or null); only the last
  // seven days count. A "story shift" is a round in which at least one person who answered held a story card. Each group is {answers, fun: {up, of, pct}, fair: {...}};
  // pct is null when nobody answered that question.
  function feedbackGroup(rows) {
    const q = (key) => {
      const given = rows.filter((r) => r[key] === true || r[key] === false);
      const up = given.filter((r) => r[key] === true).length;
      return { up, of: given.length, pct: given.length ? 100 * up / given.length : null };
    };
    return { answers: rows.length, fun: q("fun"), fair: q("fair") };
  }
  function shapeFeedback(rows, nowMs) {
    const recent = rows.filter((r) => nowMs - Date.parse(r.created) <= 7 * DAY);
    const story = new Set(recent.filter((r) => r.had_card).map((r) => r.round_id));
    return {
      all: feedbackGroup(recent),
      story: feedbackGroup(recent.filter((r) => story.has(r.round_id))),
      holders: feedbackGroup(recent.filter((r) => r.had_card)),
    };
  }

  // ---------- real source ----------
  function realApi(sb, userId) {
    const PAGE = 1000; // PostgREST answers at most 1000 rows a request
    async function all(make) {
      const out = [];
      for (let from = 0; ; from += PAGE) {
        const { data, error } = await make().range(from, from + PAGE - 1);
        if (error) throw new Error(error.message);
        out.push(...data);
        if (data.length < PAGE) return out;
      }
    }
    async function one(q) {
      const { data, error } = await q;
      if (error) throw new Error(error.message);
      return data;
    }
    async function count(q) {
      const { count: c, error } = await q;
      if (error) throw new Error(error.message);
      return c || 0;
    }
    return {
      async today() {
        const now = Date.now(), t0 = utcDayStart(now);
        const [da, ma, newToday, new7, cur, peak] = await Promise.all([
          one(sb.from("v_daily_active").select("accounts").eq("day", dayStr(t0)).maybeSingle()),
          one(sb.from("v_monthly_active").select("accounts").eq("month", monthStr(now)).maybeSingle()),
          count(sb.from("profiles").select("id", { count: "exact", head: true }).gte("created", new Date(t0).toISOString())),
          count(sb.from("profiles").select("id", { count: "exact", head: true }).gte("created", new Date(t0 - 6 * DAY).toISOString())),
          one(sb.from("v_players_online_per_minute").select("players").gte("minute", new Date(now - 3 * 60000).toISOString()).order("minute", { ascending: false }).limit(1)),
          one(sb.from("v_players_online_per_minute").select("players").gte("minute", new Date(t0).toISOString()).order("players", { ascending: false }).limit(1)),
        ]);
        return {
          activeToday: da ? da.accounts : 0, activeMonth: ma ? ma.accounts : 0, newToday, new7,
          onlineNow: cur.length ? Number(cur[0].players) : 0, peakToday: peak.length ? Number(peak[0].players) : 0,
        };
      },
      async retention() {
        const t0 = utcDayStart(Date.now());
        const rows = await one(sb.from("v_retention").select("*").gte("signup_day", dayStr(t0 - 29 * DAY)).order("signup_day", { ascending: false }));
        return shapeRetention(rows, Date.now());
      },
      async playtime() {
        const rows = await all(() => sb.from("v_playtime_per_account").select("account,display_name,created,last_seen,sessions,seconds").order("seconds", { ascending: false }));
        return rows.map((r) => ({ id: r.account, name: r.display_name || "(adsız)", created: r.created, lastSeen: r.last_seen, sessions: Number(r.sessions), seconds: Number(r.seconds), hours: Number(r.seconds) / 3600 }));
      },
      async online(range) {
        const now = Date.now();
        if (range === "7d") {
          const rows = await all(() => sb.from("v_players_online_hourly").select("hour,avg_players,peak_players").gte("hour", new Date(now - 7 * DAY).toISOString()).order("hour", { ascending: true }));
          return { unit: "hour", points: rows.map((r) => ({ t: Date.parse(r.hour), players: Number(r.peak_players) })) };
        }
        const rows = await all(() => sb.from("v_players_online_per_minute").select("minute,players").gte("minute", new Date(now - DAY).toISOString()).order("minute", { ascending: true }));
        return { unit: "minute", points: rows.map((r) => ({ t: Date.parse(r.minute), players: Number(r.players) })) };
      },
      async feedback() {
        const rows = await all(() => sb.from("shift_feedback").select("round_id,fun,fair,had_card,created").gte("created", new Date(Date.now() - 7 * DAY).toISOString()).order("created", { ascending: false }));
        return shapeFeedback(rows, Date.now());
      },
      async reports() {
        const rows = await one(sb.from("v_open_reports").select("*").order("created", { ascending: false }));
        return rows.map((r) => ({
          id: r.id, created: r.created, reason: r.reason, round: r.round_id,
          reporter: r.reporter, reporterName: r.reporter_name || r.reporter_nick || "", target: r.target,
          targetName: r.target_name || r.target_nick || "", reportsOnTarget: Number(r.reports_on_target || 0),
          targetBannedUntil: r.target_banned_until, ...shapeModeration(r),
        }));
      },
      async setAction(id, action) {
        await one(sb.from("reports").update({ admin_action: action, action_done: null }).eq("id", id));
      },
      async closeReport(id) {
        await one(sb.from("reports").update({ closed_at: new Date().toISOString(), closed_by: userId }).eq("id", id));
      },
      async ban(account, days, reason, closeReportId) {
        const until = days ? new Date(Date.now() + days * DAY).toISOString() : null;
        await one(sb.from("bans").insert({ account, until, reason, by: userId }));
        if (closeReportId != null) await this.closeReport(closeReportId);
      },
      async bans() {
        const rows = await one(sb.from("profiles").select("id,display_name,banned_until,ban_reason").gt("banned_until", new Date().toISOString()).order("banned_until", { ascending: true }));
        return rows.map((r) => ({ id: r.id, name: r.display_name || "(adsız)", until: r.banned_until, reason: r.ban_reason || "" }));
      },
      async lift(account) {
        // The ban rows (policy bans_admin_delete) and the profile's own date, which the game server reads.
        await one(sb.from("bans").delete().eq("account", account).or("until.is.null,until.gt." + new Date().toISOString()));
        await one(sb.from("profiles").update({ banned_until: null, ban_reason: null }).eq("id", account));
      },
    };
  }

  // ---------- demo source ----------
  function rng(seed) { // mulberry32
    return function () {
      seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
      let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  const NAMES = ["Deniz", "Kaan", "Elif", "Mert", "Zeynep", "Burak", "Selin", "Ege", "Defne", "Can", "Ada", "Yusuf", "Ece", "Onur", "Melis",
    "Arda", "İpek", "Emre", "Naz", "Baran", "Aylin", "Tolga", "Su", "Kerem", "Duru", "Berk", "Asya", "Mina", "Alp", "Cem", "Lale", "Orhan",
    "Pelin", "Rüzgâr", "Tuna", "Yaren", "Hakan", "Ilgın", "Umut", "Gökçe", "Sarp", "Nehir"];

  function makeDemo(nowMs) {
    const rand = rng(187);
    const t0 = utcDayStart(nowMs);
    const profiles = [];
    const sessions = []; // {account, start (ms), seconds}
    NAMES.forEach((n, i) => {
      const age = i < 8 ? Math.floor(rand() * 2) : Math.floor(Math.pow(rand(), 1.6) * 44); // sign-ups cluster recently
      const created = t0 - age * DAY + Math.floor(rand() * 20 * 3600000);
      const habit = 0.15 + rand() * 0.7; // how often this player returns
      const p = { id: "demo-" + (i + 1), name: n + (i % 3 === 0 ? String(10 + i) : ""), created: new Date(Math.min(created, nowMs - 600000)).toISOString(), bannedUntil: null, banReason: "" };
      profiles.push(p);
      const c = Date.parse(p.created);
      for (let d = utcDayStart(c); d <= t0; d += DAY) {
        const first = d === utcDayStart(c);
        if (!first && rand() > habit * Math.exp(-(d - utcDayStart(c)) / (DAY * 40))) continue;
        const k2 = 1 + Math.floor(rand() * 3);
        for (let k = 0; k < k2; k++) {
          const start = Math.max(c, d + 12 * 3600000 + Math.floor(rand() * 9 * 3600000));
          const secs = 900 + Math.floor(rand() * 4500);
          if (start + secs * 1000 > nowMs) continue;
          sessions.push({ account: p.id, start, seconds: secs });
        }
      }
    });
    // Online per minute, the last seven days: an evening hump, a lunch bump, noise.
    const online = [];
    const r2 = rng(7);
    for (let t = Math.floor((nowMs - 7 * DAY) / 60000) * 60000; t <= nowMs; t += 60000) {
      const hLocal = ((t % DAY) / 3600000 + 3) % 24; // Istanbul
      const evening = Math.exp(-Math.pow((hLocal - 21) / 2.6, 2)) * 9;
      const lunch = Math.exp(-Math.pow((hLocal - 13) / 1.6, 2)) * 3;
      const scale = 0.8 + 0.4 * rng(Math.floor(t / DAY))();
      online.push({ t, players: Math.max(0, Math.round((evening + lunch + 0.3) * scale + (r2() - 0.5) * 2.4)) });
    }
    const reports = [
      { id: 1, created: new Date(nowMs - 25 * 60000).toISOString(), reason: "Sohbette küfür ediyor, vardiyayı bozuyor.", round: "r-2231", reporter: "demo-3", target: "demo-17", reportsOnTarget: 3, server: "eu1", autoAction: "remand", reporters: 3, removals30d: 0, repeat: false },
      { id: 2, created: new Date(nowMs - 3 * 3600000).toISOString(), reason: "Sebepsiz yere mahkûmu öldürdü.", round: "r-2229", reporter: "demo-9", target: "demo-24", reportsOnTarget: 1, server: "eu1", autoAction: "none", reporters: 1, removals30d: 3, repeat: true },
      { id: 3, created: new Date(nowMs - 26 * 3600000).toISOString(), reason: "Başka bir oyuncunun adını taklit ediyor.", round: "r-2217", reporter: null, reporterName: "Misafir (Takla)", target: "demo-31", reportsOnTarget: 1, server: "eu1", autoAction: "none", reporters: 1, removals30d: 0, repeat: false },
      { id: 4, created: new Date(nowMs - 2 * DAY).toISOString(), reason: "Gemiyi bilerek patlattı.", round: "r-2208", reporter: "demo-12", target: null, targetName: "Misafir (Cevat)", reportsOnTarget: 0, server: "eu1", autoAction: "none", reporters: 0, removals30d: 0, repeat: false },
    ];
    const byId = (id) => profiles.find((p) => p.id === id);
    for (const r of reports) {
      if (r.reporter) r.reporterName = byId(r.reporter).name;
      if (r.target) r.targetName = byId(r.target).name;
    }
    const b = byId("demo-5"); b.bannedUntil = new Date(nowMs + 3 * DAY).toISOString(); b.banReason = "Tekrarlanan hakaret";
    // The thumbs of the last seven days: about 20 shifts, 3 to 9 answers each; a shift with story cards is a little less fair, as a first guess.
    const r3 = rng(209);
    const feedback = [];
    for (let k = 0; k < 20; k++) {
      const storyShift = k % 3 === 0;
      const at = nowMs - Math.floor(r3() * 7 * DAY) + 1000;
      const people = 3 + Math.floor(r3() * 7);
      for (let i = 0; i < people; i++) {
        const holder = storyShift && i === 0;
        const fun = r3() < 0.15 ? null : r3() < (holder ? 0.8 : 0.72);
        const fair = r3() < 0.15 ? null : r3() < (storyShift ? (holder ? 0.62 : 0.6) : 0.85);
        if (fun === null && fair === null) continue;
        feedback.push({ round_id: "demo-" + k, fun, fair, had_card: holder, created: new Date(at).toISOString() });
      }
    }
    return { now: nowMs, profiles, sessions, online, reports, feedback };
  }

  // D195: the columns of migration 7 as the page reads them (rows from before the migration have none of them).
  const REPEAT_REMOVALS = 3;
  function shapeModeration(r) {
    const removals = Number(r.removals_30d || 0);
    return {
      server: r.server || "", adminAction: r.admin_action || null, actionDone: r.action_done || null, autoAction: r.auto_action || null,
      reporters: Number(r.reporters_on_target || 0), removals30d: removals, repeat: removals >= REPEAT_REMOVALS,
    };
  }
  const ACTION_LABELS = { remand: "Hücreye al", remove: "Vardiyadan çıkar", clear: "Geri al" };
  const AUTO_LABELS = { remand: "Hücreye aldı", remove: "Vardiyadan çıkardı", none: "Yok" };
  // What the action column says for a report: nothing set, waiting for the server, or applied.
  function actionState(r) {
    if (!r.adminAction) return { kind: "none", text: "" };
    return r.actionDone ? { kind: "done", text: ACTION_LABELS[r.adminAction] + " (uygulandı)" } : { kind: "waiting", text: ACTION_LABELS[r.adminAction] + " (sunucu bekleniyor)" };
  }

  function demoApi(db) {
    const t0 = utcDayStart(db.now);
    const played = (id, day) => db.sessions.some((s) => s.account === id && utcDayStart(s.start) === day);
    return {
      async today() {
        const activeToday = new Set(db.sessions.filter((s) => utcDayStart(s.start) === t0).map((s) => s.account)).size;
        const m0 = Date.parse(monthStr(db.now) + "T00:00:00Z");
        const activeMonth = new Set(db.sessions.filter((s) => s.start >= m0).map((s) => s.account)).size;
        const created = (since) => db.profiles.filter((p) => Date.parse(p.created) >= since).length;
        return {
          activeToday, activeMonth, newToday: created(t0), new7: created(t0 - 6 * DAY),
          onlineNow: db.online[db.online.length - 1].players,
          peakToday: Math.max(0, ...db.online.filter((o) => o.t >= t0).map((o) => o.players)),
        };
      },
      async retention() {
        const byDay = new Map();
        for (const p of db.profiles) {
          const d = utcDayStart(Date.parse(p.created));
          const r = byDay.get(d) || { signups: 0, d1: 0, d7: 0, d30: 0 };
          r.signups++;
          for (const [k, n] of [["d1", 1], ["d7", 7], ["d30", 30]]) if (played(p.id, d + n * DAY)) r[k]++;
          byDay.set(d, r);
        }
        return shapeRetention([...byDay].map(([d, r]) => ({ signup_day: dayStr(d), ...r })), db.now);
      },
      async playtime() {
        return db.profiles.map((p) => {
          const ss = db.sessions.filter((s) => s.account === p.id);
          const seconds = ss.reduce((a, s) => a + s.seconds, 0);
          const last = ss.reduce((a, s) => Math.max(a, s.start + s.seconds * 1000), 0);
          return { id: p.id, name: p.name, created: p.created, lastSeen: last ? new Date(last).toISOString() : null, sessions: ss.length, seconds, hours: seconds / 3600 };
        });
      },
      async online(range) {
        if (range === "7d") {
          const by = new Map();
          for (const o of db.online) { const h = Math.floor(o.t / 3600000) * 3600000; by.set(h, Math.max(by.get(h) || 0, o.players)); }
          return { unit: "hour", points: [...by].map(([t, players]) => ({ t, players })) };
        }
        return { unit: "minute", points: db.online.filter((o) => o.t >= db.now - DAY) };
      },
      async feedback() { return shapeFeedback(db.feedback, db.now); },
      async reports() { return db.reports.map((r) => ({ ...r, targetBannedUntil: (db.profiles.find((p) => p.id === r.target) || {}).bannedUntil || null })); },
      async closeReport(id) { db.reports = db.reports.filter((r) => r.id !== id); },
      async setAction(id, action) { const r = db.reports.find((x) => x.id === id); if (r) { r.adminAction = action; r.actionDone = null; } },
      async ban(account, days, reason, closeReportId) {
        const p = db.profiles.find((x) => x.id === account);
        const until = days ? Date.now() + days * DAY : Date.parse("9999-12-31T00:00:00Z");
        const cur = p.bannedUntil ? Date.parse(p.bannedUntil) : 0;
        p.bannedUntil = new Date(Math.max(cur, until)).toISOString();
        p.banReason = reason;
        if (closeReportId != null) await this.closeReport(closeReportId);
      },
      async bans() {
        return db.profiles.filter((p) => p.bannedUntil && Date.parse(p.bannedUntil) > Date.now())
          .map((p) => ({ id: p.id, name: p.name, until: p.bannedUntil, reason: p.banReason }))
          .sort((a, b) => Date.parse(a.until) - Date.parse(b.until));
      },
      async lift(account) { const p = db.profiles.find((x) => x.id === account); p.bannedUntil = null; p.banReason = ""; },
    };
  }

  const api = { DAY, utcDayStart, dayStr, monthStr, isPermanent, shapeRetention, retentionTotals, filterSortPlaytime, niceMax, shapeFeedback, shapeModeration, actionState, ACTION_LABELS, AUTO_LABELS, realApi, makeDemo, demoApi };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.AdminData = api;
})(typeof window !== "undefined" ? window : globalThis);
