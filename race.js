/* NFL Unlocked · The Playoff Race.
   Renders data/race.json (built by scripts/build_race.py, prose in scripts/race_notes.py):
   exact clinch status from every way the last regular-season week can land, playoff / seed /
   title / Sacco odds from a Monte Carlo, the scenarios in words, the games that decide it with
   how much each one swings every bubble team, lineup alerts, and both lineups for every game. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const f2 = (n) => Number(n).toFixed(2);
  const pc = (p) => (p >= 99.95 ? "100" : p > 0 && p < 0.5 ? "<1" : p > 99.5 ? ">99" : String(Math.round(p))) + "%";
  const hasNU = () => typeof NU !== "undefined" && NU && NU.stamps;

  let D, T;
  const logo = (t, cls = "sm") => (t && t.logo ? `<img class="tlogo ${cls}" src="${esc(t.logo)}" alt="" loading="lazy">` : "");
  const tlink = (t) => `team.html?t=${encodeURIComponent(t.team_key)}`;
  const rec = (t) => `${t.wins}-${t.losses}`;

  function chip(t) {
    if (t.playoffs === "clinched") {
      if (t.seed_now <= 2 && t.bye === "clinched") return `<span class="rc-chip in">Bye</span>`;
      return `<span class="rc-chip in">Clinched</span>`;
    }
    if (t.playoffs === "alive") return `<span class="rc-chip alive">Alive</span>`;
    if (t.sacco === "locked") return `<span class="rc-chip sacco">Sacco Bowl</span>`;
    return `<span class="rc-chip out">Out</span>`;
  }

  /* ── hero ─────────────────────────────────────────────── */
  function hero() {
    const alive = D.teams.filter((t) => t.playoffs === "alive").sort((a, b) => b.p_playoffs - a.p_playoffs);
    const clinched = D.teams.filter((t) => t.playoffs === "clinched");
    const fav = [...D.teams].sort((a, b) => b.p_title - a.p_title)[0];
    const big = D.games[0];
    return `
      <section class="dark roast-hero rc-hero">
        <div class="hero-grid">
          <div>
            <div class="filed"><span class="tag-red">The Playoff Race · Week ${D.week}</span>
              <span class="eyebrow">Last week of the regular season · ${D.field} of ${D.teams_n} make it</span></div>
            <h1 class="display">${esc(D.headline)}
              <span class="kick">${esc(D.kicker)}</span></h1>
            <p class="lede">${esc(D.format)}</p>
            <div class="hero-actions">
              <a class="btn-red" href="#needs">What everyone needs →</a>
              <a class="btn-ghost" href="#games">The games →</a>
              <a class="btn-ghost" href="#title">Title odds →</a>
            </div>
          </div>
          <div class="board">
            <div class="eyebrow">Odds to make it · the bubble</div>
            ${alive.map((t, i) => `<a class="board-row" href="#n-${t.team_id}">
              <span class="bn">${t.seed_now}</span>
              <span class="bt">${esc(t.name)}<small>${esc(t.manager)} · ${rec(t)}</small></span>
              <span class="bm${i < 2 ? " up" : ""}">${pc(t.p_playoffs)}</span></a>`).join("")}
            <a class="see-all" href="#table">The full table →</a>
          </div>
        </div>
      </section>
      <section class="statbug">
        <div class="cell"><div class="eyebrow">Clinched</div><div class="v">${clinched.length}</div><div class="s">${clinched.map((t) => esc(t.manager)).join(", ")}</div></div>
        <div class="cell"><div class="eyebrow">Chairs left</div><div class="v red">${D.field - clinched.length}</div><div class="s">${alive.length} teams still alive for them</div></div>
        <div class="cell"><div class="eyebrow">Biggest game</div><div class="v">${esc(T[big.a].manager)} v ${esc(T[big.b].manager)}</div><div class="s">${esc(T[big.a].name)} vs ${esc(T[big.b].name)}</div></div>
        <div class="cell"><div class="eyebrow">Title favorite</div><div class="v">${pc(fav.p_title)}</div><div class="s">${esc(fav.name)} (${esc(fav.manager)})</div></div>
      </section>`;
  }

  /* ── the table ────────────────────────────────────────── */
  function table() {
    const n = D.teams_n;
    return `<section class="rc-sec" id="table">
      <div class="sec-top"><h2 class="h-sec">The Table</h2><span class="note">Seeded by record, then points for</span></div>
      <hr class="rule-h">
      <div class="rc-tbl">
        <div class="rc-tr hd"><span>Seed</span><span>Team</span><span>W-L</span><span class="hide-s">PF</span><span>Status</span>
          <span>Playoffs</span><span class="hide-s">Seed odds · 1 to 6</span><span class="hide-s">Title</span></div>
        ${D.teams.map((t) => `
        <a class="rc-tr${t.seed_now === D.field ? " cut" : ""}${t.seed_now === n - 3 ? " bowl" : ""}${t.playoffs === "alive" ? " live" : ""}" href="${tlink(t)}">
          <span class="sd">${t.seed_now}</span>
          <span class="nm">${logo(t)}<span><b>${esc(t.name)}</b><small>${esc(t.manager)}</small></span></span>
          <span class="num">${rec(t)}</span>
          <span class="num hide-s">${f2(t.points_for)}</span>
          <span>${chip(t)}</span>
          <span class="po"><i class="bar"><i style="width:${t.p_playoffs}%"></i></i><b class="num">${pc(t.p_playoffs)}</b></span>
          <span class="sdo hide-s">${t.p_seed.slice(0, D.field).map((p, i) =>
            `<i title="${i + 1} seed: ${pc(p)}" style="--a:${Math.min(1, p / 60).toFixed(2)}">${p >= 0.5 ? Math.round(p) : ""}</i>`).join("")}</span>
          <span class="num hide-s">${t.p_title >= 0.5 ? pc(t.p_title) : "—"}</span>
        </a>`).join("")}
      </div>
      <p class="rc-small">The heavy rule is the playoff line. The thin red rule marks the Sacco Bowl: the bottom three seeds.
        Seed odds are the share of simulated weeks that end with the team in that seed.</p>
    </section>`;
  }

  /* ── what everyone needs ──────────────────────────────── */
  function needs() {
    const order = D.teams.filter((t) => t.playoffs === "alive");
    const done = D.teams.filter((t) => t.playoffs !== "alive");
    const card = (t) => {
      const S = D.scenarios[t.team_id] || { line: "", rows: [] };
      return `<article class="rc-need" id="n-${t.team_id}">
        <header>${logo(t, "")}<div><b>${esc(t.name)}</b><small>${esc(t.manager)} · ${rec(t)} · ${f2(t.points_for)} PF</small></div>
          <span class="rc-pct"><b>${pc(t.p_playoffs)}</b><small>to make it</small></span></header>
        <p class="ln">${esc(S.line)}</p>
        ${S.rows.length ? `<dl>${S.rows.map(([a, b]) => `<dt>${esc(a)}</dt><dd>${esc(b)}</dd>`).join("")}</dl>` : ""}
      </article>`;
    };
    return `<section class="rc-sec" id="needs">
      <div class="sec-top"><h2 class="h-sec">What Everyone Needs</h2><span class="note">Exact. Checked against all ${D.outcomes.toLocaleString("en-US")} outcomes</span></div>
      <hr class="rule-h">
      <p class="rc-lede">A week is two games: the head-to-head and the median. <b>2-0</b> means win both, <b>1-1</b> either one.
        Where a result leaves teams tied on record, points for breaks it, and nobody knows those until Monday night,
        so the gaps going in are listed.</p>
      <div class="rc-needs">${order.map(card).join("")}</div>
      <div class="rc-done">${done.map((t) => `<div><span class="nm">${logo(t)}<b>${esc(t.name)}</b></span>${chip(t)}<span class="ln">${esc((D.scenarios[t.team_id] || {}).line || "")}</span></div>`).join("")}</div>
    </section>`;
  }

  /* ── the games ────────────────────────────────────────── */
  function lineup(tid) {
    const L = D.lineups[tid];
    const fx = Object.fromEntries((T[tid].fixes || []).map((f) => [f.out + "|" + f.slot, f]));
    const row = (p, bench) => {
      const bad = !bench && (p.name === "(Empty)" || !(p.proj > 0));
      return `<div class="lu-r${bad ? " bad" : ""}${bench ? " bn" : ""}"><span class="sl">${esc(p.slot)}</span>
        <span class="pl">${esc(p.name)}${p.nfl ? ` <small>${esc(p.nfl)}</small>` : ""}${p.inj ? ` <em>${esc(p.inj)}</em>` : ""}</span>
        <span class="pj num">${p.proj == null ? "—" : f2(p.proj)}</span></div>`;
    };
    return `<div class="lu"><div class="lu-hd">${logo(T[tid])}<b>${esc(T[tid].name)}</b><span class="num">${f2(L.proj)}</span></div>
      ${L.starters.map((p) => row(p)).join("")}
      <div class="lu-sub">Bench</div>
      ${L.bench.filter((p) => p.name !== "(Empty)").map((p) => row(p, true)).join("")}</div>`;
  }

  function games() {
    return `<section class="rc-sec" id="games">
      <div class="sec-top"><h2 class="h-sec">The Games That Decide It</h2><span class="note">Ranked by how much they move the race</span></div>
      <hr class="rule-h">
      <p class="rc-lede">Win odds use Yahoo's projection for this week (holes filled, see below) blended with season form.
        The swing line is each team's playoff odds if the left team wins, then if the right team wins.
        Yahoo projects the median at <b>${f2(D.projected_median)}</b>.</p>
      ${D.games.map((g, i) => {
        const A = T[g.a], B = T[g.b];
        const fav = g.p_a >= g.p_b ? "a" : "b";
        const even = Math.round(g.p_a) === Math.round(g.p_b);
        return `<article class="rc-game${i === 0 ? " lead" : ""}${g.stakes < 1 ? " quiet" : ""}">
          <div class="gm-line">
            <a class="gm-t" href="${tlink(A)}">${logo(A, "")}<span><b>${esc(A.name)}</b><small>${esc(A.manager)} · ${rec(A)} · proj ${f2(g.proj_a)}</small></span></a>
            <div class="gm-mid">
              <div class="gm-p"><span class="${fav === "a" && !even ? "fav" : ""}">${pc(g.p_a)}</span><span class="${fav === "b" && !even ? "fav" : ""}">${pc(g.p_b)}</span></div>
              <div class="gm-bar${even ? " even" : ""} ${fav}"><i style="width:${fav === "a" ? g.p_a : g.p_b}%"></i></div>
            </div>
            <a class="gm-t r" href="${tlink(B)}"><span><b>${esc(B.name)}</b><small>${esc(B.manager)} · ${rec(B)} · proj ${f2(g.proj_b)}</small></span>${logo(B, "")}</a>
          </div>
          ${g.note ? `<p class="gm-note">${esc(g.note)}</p>` : ""}
          ${g.swing.length ? `<div class="gm-sw"><div class="sw-hd"><span>Playoff odds</span><span>If ${esc(A.manager)} wins</span><span>If ${esc(B.manager)} wins</span></div>
            ${g.swing.map((s) => `<div class="sw-r"><span>${esc(T[s.team_id].name)}</span>
              <span class="num${s.if_a > s.if_b ? " up" : ""}">${pc(s.if_a)}</span><span class="num${s.if_b > s.if_a ? " up" : ""}">${pc(s.if_b)}</span></div>`).join("")}</div>`
            : `<p class="gm-note dim">Moves nobody's playoff odds.</p>`}
          <details class="gm-lu"><summary>Both lineups ▸</summary><div class="lu-2">${lineup(g.a)}${lineup(g.b)}</div></details>
        </article>`;
      }).join("")}
    </section>`;
  }

  /* ── lineup watch ─────────────────────────────────────── */
  function watch() {
    const live = D.alerts.filter((a) => a.stakes);
    if (!live.length) return "";
    const by = {};
    live.forEach((a) => (by[a.team_id] = by[a.team_id] || []).push(a));
    return `<section class="rc-sec" id="lineups">
      <div class="sec-top"><h2 class="h-sec">Lineup Watch</h2><span class="note">As of Tuesday night · teams with something on the line</span></div>
      <hr class="rule-h">
      <p class="rc-lede">Empty slots and starters projected for zero, on teams still playing for a playoff spot or to dodge the Sacco Bowl.
        The odds above assume these get fixed. If they do not, they get worse.</p>
      <div class="rc-watch">${Object.entries(by).map(([tid, as]) => {
        const t = T[tid];
        return `<div class="w-card"><div class="w-hd">${logo(t)}<b>${esc(t.name)}</b><span>${esc(t.manager)}</span>
          <span class="num">${f2(t.proj)} → ${f2(t.proj_fixed)}</span></div>
          <ul>${as.map((a) => {
            const f = (t.fixes || []).find((x) => x.out === (a.player || "(Empty)") && x.slot === a.slot);
            return `<li><b>${esc(a.text)}.</b> ${f ? (f.in ? `Start ${esc(f.in)} (${f2(f.proj)}).` : `Nothing on the bench fits. Hit the wire.`) : ""}</li>`;
          }).join("")}</ul></div>`;
      }).join("")}</div>
    </section>`;
  }

  /* ── title odds + bracket ─────────────────────────────── */
  function title() {
    const c = [...D.teams].filter((t) => t.p_title >= 0.5 || t.p_playoffs >= 1).sort((a, b) => b.p_title - a.p_title);
    const max = Math.max(...c.map((t) => t.p_title));
    const s = D.teams.slice(0, D.field);
    const slot = (t, k) => `<div class="bk-t">${k}<b>${esc(t.name)}</b><small>${esc(t.manager)}</small></div>`;
    return `<section class="rc-sec" id="title">
      <div class="sec-top"><h2 class="h-sec">Who Wins It</h2><span class="note">Weeks 15 to 17 · bracket played out on season form</span></div>
      <hr class="rule-h">
      <div class="rc-two">
        <div>
          <div class="rc-bars">${c.map((t) => `<div class="tb-r"><span class="nm">${logo(t)}<b>${esc(t.name)}</b></span>
            <span class="tb"><i style="width:${(100 * t.p_title / max).toFixed(1)}%"></i></span>
            <span class="num">${pc(t.p_title)}</span><span class="num dim">${pc(t.p_final)} final</span></div>`).join("")}</div>
          <p class="rc-small">Title odds include the chance of not making it. A bye is worth a lot: two wins instead of three.</p>
        </div>
        <div class="bk">
          <div class="eyebrow">If it ended today</div>
          <div class="bk-g"><div class="bk-h">Week 15</div>${slot(s[2], "3")}${slot(s[5], "6")}</div>
          <div class="bk-g"><div class="bk-h">Week 15</div>${slot(s[3], "4")}${slot(s[4], "5")}</div>
          <div class="bk-g"><div class="bk-h">Week 16 · bye</div>${slot(s[0], "1")}<div class="bk-t dim">v 4/5 winner</div></div>
          <div class="bk-g"><div class="bk-h">Week 16 · bye</div>${slot(s[1], "2")}<div class="bk-t dim">v 3/6 winner</div></div>
          <p class="rc-small">No reseeding: the 1 seed gets the 4-5 winner whoever it is.</p>
        </div>
      </div>
    </section>`;
  }

  /* ── the Sacco ────────────────────────────────────────── */
  function sacco() {
    const c = D.teams.filter((t) => t.sacco !== "safe" || t.p_sacco >= 0.5).sort((a, b) => b.p_sacco - a.p_sacco || b.p_sacco_bowl - a.p_sacco_bowl);
    return `<section class="rc-sec" id="sacco">
      <div class="sec-top"><h2 class="h-sec">The Sacco Watch</h2><span class="note">Bottom three seeds · loser keeps the Sacco</span></div>
      <hr class="rule-h">
      <p class="rc-lede">${esc(D.sacco_note)}</p>
      <div class="rc-tbl sc">
        <div class="rc-tr hd"><span>Seed</span><span>Team</span><span>W-L</span><span>In the bowl</span><span>12 seed</span><span>Takes the Sacco</span></div>
        ${c.map((t) => `<a class="rc-tr" href="${tlink(t)}"><span class="sd">${t.seed_now}</span>
          <span class="nm">${logo(t)}<span><b>${esc(t.name)}</b><small>${esc(t.manager)}</small></span></span>
          <span class="num">${rec(t)}</span><span class="num">${pc(t.p_sacco_bowl)}</span>
          <span class="num">${pc(t.p_seed[D.teams_n - 3])}</span><span class="num red">${pc(t.p_sacco)}</span></a>`).join("")}
      </div>
    </section>`;
  }

  function method() {
    const built = new Date(D.built_at);
    return `<section class="rc-sec rc-method"><div class="eyebrow">How this works</div>
      <p class="rc-small">${esc(D.method)} Built ${esc(built.toLocaleString(undefined, { weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }))}.</p></section>`;
  }

  function render(db) {
    D = db;
    T = Object.fromEntries(db.teams.map((t) => [t.team_id, t]));
    $("#app").innerHTML = `<div class="rc">${hero()}${table()}${needs()}${games()}${watch()}${title()}${sacco()}${method()}
      ${hasNU() && NU.endband ? NU.endband({ last_updated: db.built_at }) : ""}</div>`;
    const h = location.hash.slice(1);
    if (h) { const el = document.getElementById(h); if (el) setTimeout(() => el.scrollIntoView(), 60); }
  }

  fetch("data/race.json", { cache: "no-store" })
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(render)
    .catch(() => { $("#app").innerHTML = `<p class="empty pad">The playoff race is not built yet. Check back Tuesday.</p>`; });
})();
