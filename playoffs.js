/* NFL Unlocked · The Playoffs (weeks 15-17).
   Renders data/bracket.json (built by scripts/build_playoffs.py, prose in scripts/playoff_notes.py):
   how the bracket works, the bracket itself with Week 15 projections and win odds, title odds from
   simulated brackets, the case for and against each of the six, the season in review, winners and
   losers, the final power rankings against the preseason model, the season's records and the Sacco Bowl.
   Borrows the game, table and bar styles from race.css; playoffs.css holds the rest. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const f1 = (n) => Number(n).toFixed(1);
  const f2 = (n) => Number(n).toFixed(2);
  const pc = (p) => (p >= 99.95 ? "100" : p > 0 && p < 0.5 ? "<1" : p > 99.5 ? ">99" : String(Math.round(p))) + "%";
  const hasNU = () => typeof NU !== "undefined" && NU && NU.endband;

  let D, T;
  const logo = (t, cls = "sm") => (t && t.logo ? `<img class="tlogo ${cls}" src="${esc(t.logo)}" alt="" loading="lazy">` : "");
  const tlink = (t) => `team.html?t=${encodeURIComponent(t.team_key)}`;
  const rec = (t) => `${t.wins}-${t.losses}`;
  const seedTag = (t) => `<span class="po-seed">${t.seed}</span>`;

  /* ── hero ─────────────────────────────────────────────── */
  function hero() {
    const six = D.teams.filter((t) => t.seed <= 6).sort((a, b) => b.p_title - a.p_title);
    return `
      <section class="dark roast-hero rc-hero">
        <div class="hero-grid">
          <div>
            <div class="filed"><span class="tag-red">The Playoffs · Week ${D.week}</span>
              <span class="eyebrow">Six teams · three weeks · one Sacco</span></div>
            <h1 class="display">${esc(D.headline)}
              <span class="kick">${esc(D.kicker)}</span></h1>
            <p class="lede">${esc(D.lede)}</p>
            <div class="hero-actions">
              <a class="btn-red" href="#bracket">The bracket →</a>
              <a class="btn-ghost" href="#how">How it works →</a>
              <a class="btn-ghost" href="#season">The season →</a>
            </div>
          </div>
          <div class="board">
            <div class="eyebrow">Title odds</div>
            ${six.map((t, i) => `<a class="board-row" href="#f-${t.team_id}">
              <span class="bn">${t.seed}</span>
              <span class="bt">${esc(t.name)}<small>${esc(t.manager)} · ${rec(t)}</small></span>
              <span class="bm${i === 0 ? " up" : ""}">${pc(t.p_title)}</span></a>`).join("")}
            <a class="see-all" href="#odds">Every round →</a>
          </div>
        </div>
      </section>
      ${statbug()}`;
  }

  function statbug() {
    const fav = [...D.teams].sort((a, b) => b.p_title - a.p_title)[0];
    // a lower seed favoured in its own quarterfinal
    const qOpen = D.quarterfinals.some((q) => !q.result);
    const up = qOpen ? D.quarterfinals.filter((q) => !q.result).map((q) => {
      const [hi, lo] = T[q.a].seed < T[q.b].seed ? [T[q.a], T[q.b]] : [T[q.b], T[q.a]];
      return { hi, lo, p: lo.team_id === q.a ? q.p_a : 100 - q.p_a };
    }).filter((x) => x.p > 50).sort((x, y) => y.p - x.p)[0]
      // after the quarterfinals: the best underdog shot in the semifinals
      : D.semifinals.filter((s) => !s.result && s.opps.length === 1)
        .map((s) => ({ hi: T[s.top], lo: T[s.opps[0].team_id], p: 100 - s.opps[0].p_top }))
        .sort((x, y) => y.p - x.p)[0];
    const sac = [...D.teams].sort((a, b) => b.p_sacco - a.p_sacco)[0];
    return `<section class="statbug">
      <div class="cell"><div class="eyebrow">Title favourite</div><div class="v">${pc(fav.p_title)}</div><div class="s">${esc(fav.name)} (${esc(fav.manager)})</div></div>
      <div class="cell"><div class="eyebrow">The field</div><div class="v">${100 - Math.round(fav.p_title)}%</div><div class="s">Everybody else, combined</div></div>
      ${up ? `<div class="cell"><div class="eyebrow">${qOpen ? "Upset alert" : "Best underdog"} · Week ${D.week}</div><div class="v red">${pc(up.p)}</div>
        <div class="s">the ${up.lo.seed} seed (${esc(up.lo.manager)}) over the ${up.hi.seed} (${esc(up.hi.manager)})</div></div>` : ""}
      <div class="cell"><div class="eyebrow">Sacco favourite</div><div class="v red">${pc(sac.p_sacco)}</div><div class="s">${esc(sac.name)} (${esc(sac.manager)})</div></div>
    </section>`;
  }

  /* ── how it works ─────────────────────────────────────── */
  function how() {
    return `<section class="rc-sec" id="how">
      <div class="sec-top"><h2 class="h-sec">How The Playoffs Work</h2><span class="note">Yahoo league settings</span></div>
      <hr class="rule-h">
      <div class="po-dates">${D.dates.map((d) => `<div class="po-date">
        <span class="eyebrow">Week ${d.week} · ${esc(d.dates)}</span><b>${esc(d.round)}</b><p>${esc(d.what)}</p></div>`).join("")}</div>
      <ol class="po-rules">${D.format.map((f) => `<li><b>${esc(f.title)}</b><span>${esc(f.text)}</span></li>`).join("")}</ol>
    </section>`;
  }

  /* ── the bracket ──────────────────────────────────────── */
  function side(t, right) {
    return `<a class="gm-t${right ? " r" : ""}" href="${tlink(t)}">${right ? "" : logo(t, "")}
      <span><b>${seedTag(t)} ${esc(t.name)}</b><small>${esc(t.manager)} · ${rec(t)} · ${f1(t.avg)} a week</small></span>${right ? logo(t, "") : ""}</a>`;
  }

  function alerts(t, list) {
    if (!list.length) return "";
    return `<li><b>${esc(t.manager)}:</b> ${list.map((a) => a.kind === "zero"
      ? `${esc(a.name)} is ${a.status === "O" ? "out" : "not active"} and starting at ${esc(a.slot)} (0.00). Use ${esc(a.fix)} (${f2(a.fix_proj)}).`
      : `${esc(a.fix)} (${f2(a.fix_proj)}) is on the bench behind ${esc(a.name)} (${f2(a.proj)}) at ${esc(a.slot)}.`).join(" ")}</li>`;
  }

  function series(s, ma, mb) {
    if (!s) return "First meeting.";
    const lead = s.a_wins === s.b_wins ? `Tied ${s.a_wins}-${s.b_wins}` :
      s.a_wins > s.b_wins ? `${esc(ma)} leads ${s.a_wins}-${s.b_wins}` : `${esc(mb)} leads ${s.b_wins}-${s.a_wins}`;
    return `${lead} all time${s.streak && s.streak.n > 1 ? `, ${esc(s.streak.who)} has won ${s.streak.n} straight` : ""}.`;
  }
  const metLine = (m, ma, mb) => m.length ? " This season: " + m.map((x) =>
    `Week ${x.week}, ${x.a > x.b ? esc(ma) : esc(mb)} ${f2(Math.max(x.a, x.b))} to ${f2(Math.min(x.a, x.b))}`).join("; ") + "." : "";

  function quarter(q) {
    const a = T[q.a], b = T[q.b];
    const fa = q.p_a >= 50;
    const pa = q.p_a, pb = 100 - q.p_a;
    const al = alerts(a, q.alerts_a) + alerts(b, q.alerts_b);
    return `<article class="rc-game lead po-game">
      <div class="po-round">Quarterfinal · Week ${q.week} · ${a.seed} v ${b.seed}</div>
      <div class="gm-line">
        ${side(a)}
        <div>${q.result ? `<div class="gm-p"><span class="${q.result.winner === q.a ? "fav" : ""}">${f2(q.result.a)}</span><span class="${q.result.winner === q.b ? "fav" : ""}">${f2(q.result.b)}</span></div>
          <div class="po-proj"><span>${pc(pa)}</span><small>Final · odds going in</small><span>${pc(pb)}</span></div>` : `<div class="gm-p"><span class="${fa ? "fav" : ""}">${pc(pa)}</span><span class="${fa ? "" : "fav"}">${pc(pb)}</span></div>
          <div class="gm-bar${fa ? "" : " b"}"><i style="width:${Math.max(pa, pb)}%"></i></div>`}
          <div class="po-proj"><span>${f2(q.proj_a)}</span><small>Yahoo proj.</small><span>${f2(q.proj_b)}</span></div>
          ${q.fixed_a !== q.proj_a || q.fixed_b !== q.proj_b ? `<div class="po-proj fx"><span>${f2(q.fixed_a)}</span><small>lineups fixed</small><span>${f2(q.fixed_b)}</span></div>` : ""}
        </div>
        ${side(b, true)}
      </div>
      <p class="gm-note">${series(q.series, a.manager, b.manager)}${metLine(q.met, a.manager, b.manager)}</p>
      ${al && !q.result ? `<div class="po-alert"><div class="eyebrow red">Fix this before kickoff</div><ul>${al}</ul></div>` : ""}
    </article>`;
  }

  function semi(s) {
    const top = T[s.top];
    // once the quarterfinal is played the semifinal is a real game: render it like one
    if (s.opps.length === 1) {
      const o = s.opps[0], b = T[o.team_id];
      if (o.proj_top != null) return quarter({
        a: s.top, b: o.team_id, week: s.week, p_a: o.p_top, proj_a: o.proj_top, proj_b: o.proj_opp,
        fixed_a: o.fixed_top, fixed_b: o.fixed_opp, alerts_a: o.alerts_top || [], alerts_b: o.alerts_opp || [],
        series: o.series, met: o.met, result: s.result,
      }).replace("Quarterfinal ·", "Semifinal ·");
    }
    return `<article class="po-semi">
      <div class="po-round">Semifinal · Week ${s.week} · ${top.seed} seed</div>
      <div class="po-semi-top">${logo(top, "")}<span><b>${seedTag(top)} ${esc(top.name)}</b><small>${esc(top.manager)} · ${rec(top)} · bye in Week ${D.quarterfinals[0].week}</small></span></div>
      <div class="po-vs">versus the winner of ${s.opps.map((o) => T[o.team_id].seed).join(" v ")}</div>
      ${s.opps.map((o) => {
        const t = T[o.team_id];
        return `<div class="po-opp"><span class="nm">${logo(t)}<span><b>${esc(t.name)}</b><small>${pc(o.p)} to get there</small></span></span>
          <span class="po-h2h"><small>${esc(top.manager)} would be</small><b class="num ${o.p_top >= 50 ? "" : "red"}">${pc(o.p_top)}</b></span></div>
          <p class="po-small">${series(o.series, top.manager, t.manager)}${metLine(o.met, top.manager, t.manager)}</p>`;
      }).join("")}
    </article>`;
  }

  function bracket() {
    return `<section class="rc-sec" id="bracket">
      <div class="sec-top"><h2 class="h-sec">The Bracket</h2><span class="note">No reseeding · byes for 1 and 2</span></div>
      <hr class="rule-h">
      <p class="rc-lede">Win odds use this week's Yahoo projections, with the obvious lineup holes filled, blended with season form. Red is the favourite. Played games show the final score.</p>
      <div class="po-cols">
        <div><div class="eyebrow po-colh">Week ${D.quarterfinals[0].week} · Quarterfinals${D.quarterfinals.every((q) => q.result) ? " · final" : ""}</div>${D.quarterfinals.map(quarter).join("")}</div>
        <div><div class="eyebrow po-colh">Week ${D.semifinals[0].week} · Semifinals</div>${D.semifinals.map(semi).join("")}</div>
      </div>
      <div class="po-final">
        <div class="eyebrow po-colh">Week ${D.semifinals[0].week + 1} · The Final · most likely matchups</div>
        ${D.finals.map((f, i) => `<div class="po-fr${i ? "" : " lead"}"><span class="nm">${logo(T[f.a])}<b>${esc(T[f.a].manager)}</b></span><span class="v">v</span>
          <span class="nm">${logo(T[f.b])}<b>${esc(T[f.b].manager)}</b></span><i class="bar"><i style="width:${(f.p / D.finals[0].p * 100).toFixed(1)}%"></i></i><b class="num">${pc(f.p)}</b></div>`).join("")}
      </div>
    </section>`;
  }

  /* ── favourites ───────────────────────────────────────── */
  function odds() {
    const six = D.teams.filter((t) => t.seed <= 6).sort((a, b) => b.p_title - a.p_title);
    const F = Object.fromEntries(D.favorites.map((f) => [f.team_id, f]));
    return `<section class="rc-sec" id="odds">
      <div class="sec-top"><h2 class="h-sec">Who Wins It</h2><span class="note">${(D.method.match(/^[\d,]+/) || [""])[0]} simulated brackets</span></div>
      <hr class="rule-h">
      <div class="rc-tbl po-odds">
        <div class="rc-tr hd"><span>Seed</span><span>Team</span><span class="hide-s">Form</span><span>Semis</span><span>Final</span><span>Title</span></div>
        ${six.map((t) => `<a class="rc-tr" href="#f-${t.team_id}">
          <span class="sd">${t.seed}</span>
          <span class="nm">${logo(t)}<span><b>${esc(t.name)}</b><small>${esc(t.manager)} · ${rec(t)}</small></span></span>
          <span class="num hide-s">${f1(t.form)}</span>
          <span class="num">${pc(t.p_semis)}</span>
          <span class="num">${pc(t.p_final)}</span>
          <span class="po"><i class="bar"><i style="width:${t.p_title}%"></i></i><b class="num">${pc(t.p_title)}</b></span>
        </a>`).join("")}
      </div>
      <div class="po-cases">${six.map((t) => {
        const f = F[t.team_id] || {};
        return `<article class="rc-need" id="f-${t.team_id}">
          <header>${logo(t, "")}<div><b>${esc(t.name)}</b><small>${t.seed} seed · ${esc(t.manager)} · ${rec(t)} · ${esc(f.tag || "")}</small></div>
            <span class="rc-pct"><b>${pc(t.p_title)}</b><small>title</small></span></header>
          <dl><dt>The case for</dt><dd>${esc(f.for || "")}</dd><dt>The case against</dt><dd>${esc(f.against || "")}</dd></dl>
        </article>`;
      }).join("")}</div>
    </section>`;
  }

  /* ── the season ───────────────────────────────────────── */
  function season() {
    return `<section class="rc-sec" id="season">
      <div class="sec-top"><h2 class="h-sec">The Season, Fourteen Weeks In</h2><span class="note">What happened</span></div>
      <hr class="rule-h">
      <div class="po-story">${D.story.map((s) => `<article><span class="e" aria-hidden="true">${s.emoji}</span>
        <b>${esc(s.title)}</b><p>${esc(s.text)}</p></article>`).join("")}</div>
    </section>`;
  }

  function wl() {
    const card = (x, cls) => {
      const t = T[x.team_id];
      return `<a class="po-wl-r ${cls}" href="${tlink(t)}">${logo(t)}<span><b>${esc(x.title)}</b><small>${esc(t.name)}</small>
        <em>${esc(x.text)}</em></span><span class="st">${esc(x.stat)}</span></a>`;
    };
    return `<section class="rc-sec" id="winners">
      <div class="sec-top"><h2 class="h-sec">Winners And Losers</h2><span class="note">The regular season</span></div>
      <hr class="rule-h">
      <div class="po-wl">
        <div><div class="po-wl-h">Biggest winners</div>${D.winners.map((x) => card(x, "w")).join("")}</div>
        <div><div class="po-wl-h l">Biggest losers</div>${D.losers.map((x) => card(x, "l")).join("")}</div>
      </div>
    </section>`;
  }

  /* ── final rankings ───────────────────────────────────── */
  function rankings() {
    const rows = [...D.teams].sort((a, b) => a.power_rank - b.power_rank);
    const mv = (t) => {
      const d = t.pre_rank - t.power_rank;
      return d > 0 ? `<span class="mv up">▲${d}</span>` : d < 0 ? `<span class="mv dn">▼${-d}</span>` : `<span class="mv eq">—</span>`;
    };
    const lk = (v) => `${v > 0 ? "+" : ""}${f1(v)}`;
    return `<section class="rc-sec" id="rankings">
      <div class="sec-top"><h2 class="h-sec">Final Power Rankings</h2><span class="note">Against the preseason model</span></div>
      <hr class="rule-h">
      <div class="rc-tbl po-rank">
        <div class="rc-tr hd"><span>Rank</span><span>Team</span><span>Pre</span><span>W-L</span><span class="hide-s">PF</span>
          <span class="hide-s">All-play</span><span class="hide-s">Luck</span><span class="hide-s">Best lineup</span><span>Seed</span></div>
        ${rows.map((t) => `<a class="rc-tr${t.seed <= 6 ? "" : " out"}" href="${tlink(t)}">
          <span class="sd">${t.power_rank}</span>
          <span class="nm">${logo(t)}<span><b>${esc(t.name)}</b><small>${esc(t.blurb)}</small></span></span>
          <span class="num">${t.pre_rank} ${mv(t)}</span>
          <span class="num">${rec(t)}</span>
          <span class="num hide-s">${f2(t.points_for)}</span>
          <span class="num hide-s">${esc(t.all_play)}</span>
          <span class="num hide-s ${t.luck < 0 ? "red" : ""}">${lk(t.luck)}</span>
          <span class="num hide-s">${esc(t.optimal_record)}</span>
          <span>${t.seed <= 6 ? `<span class="rc-chip in">${t.seed} seed</span>` : t.seed >= 12 ? `<span class="rc-chip sacco">Sacco</span>` : `<span class="rc-chip out">${t.seed}</span>`}</span>
        </a>`).join("")}
      </div>
      <p class="rc-small">Pre is where the draft model ranked the team in September; the arrow is how far the final power ranking moved from it.
        Luck is head-to-head wins gained or lost to the schedule. Best lineup is the record with the best possible lineup every week.</p>
    </section>`;
  }

  /* ── by the numbers ───────────────────────────────────── */
  function numbers() {
    const N = D.numbers;
    const row = (l, r, s) => `<div class="po-n-r"><span>${l}</span><b class="num">${r}</b>${s ? `<small>${s}</small>` : ""}</div>`;
    const g = (x) => row(`${esc(T[x.winner].manager)} over ${esc(T[x.loser].manager)}`, f2(x.margin), `Week ${x.week}, ${f2(x.wp)} to ${f2(x.lp)}`);
    return `<section class="rc-sec" id="numbers">
      <div class="sec-top"><h2 class="h-sec">By The Numbers</h2><span class="note">League average ${f2(N.league_avg)} a week</span></div>
      <hr class="rule-h">
      <div class="po-nums">
        <div><div class="eyebrow">Best weeks</div>${N.high.map((x) => row(esc(T[x.team_id].name), f2(x.pts), `Week ${x.week}`)).join("")}</div>
        <div><div class="eyebrow">Worst weeks</div>${N.low.map((x) => row(esc(T[x.team_id].name), f2(x.pts), `Week ${x.week}`)).join("")}</div>
        <div><div class="eyebrow">Biggest blowouts</div>${N.blowouts.map(g).join("")}</div>
        <div><div class="eyebrow">Closest games</div>${N.closest.map(g).join("")}</div>
        <div><div class="eyebrow">Best buys</div>${N.bargains.map((b) => row(`${esc(b.name)} <small>$${b.cost}</small>`, f1(b.pts), esc(T[b.team_id].manager))).join("")}</div>
        <div><div class="eyebrow">Worst buys</div>${N.money_pits.map((b) => row(`${esc(b.name)} <small>$${b.cost}</small>`, f1(b.pts), esc(T[b.team_id].manager))).join("")}</div>
      </div>
    </section>`;
  }

  /* ── the Sacco ────────────────────────────────────────── */
  function sacco() {
    const S = D.sacco;
    const ids = [...S.play_in, S.waiting];
    return `<section class="rc-sec" id="sacco">
      <div class="sec-top"><h2 class="h-sec">The Sacco Bowl</h2><span class="note">Bottom three seeds · loser keeps the Sacco</span></div>
      <hr class="rule-h">
      <p class="rc-lede">${esc(S.note)}</p>
      <div class="rc-tbl sc">
        <div class="rc-tr hd"><span>Seed</span><span>Team</span><span>W-L</span><span>Week ${D.quarterfinals[0].week}</span><span>In the final</span><span>Takes the Sacco</span></div>
        ${ids.map((k) => { const t = T[k]; return `<a class="rc-tr" href="${tlink(t)}"><span class="sd">${t.seed}</span>
          <span class="nm">${logo(t)}<span><b>${esc(t.name)}</b><small>${esc(t.manager)}</small></span></span>
          <span class="num">${rec(t)}</span><span class="num">${(() => { const w = (S.scores || {})[D.quarterfinals[0].week]; return w && k !== S.waiting ? f2(w[k]) : k === S.waiting ? "waits" : "play-in"; })()}</span>
          <span class="num">${pc(t.p_sacco_bowl)}</span><span class="num red">${pc(t.p_sacco)}</span></a>`; }).join("")}
      </div>
    </section>`;
  }

  function method() {
    const built = new Date(D.built_at);
    return `<section class="rc-sec rc-method"><div class="eyebrow">How the odds work</div>
      <p class="rc-small">${esc(D.method)} Built ${esc(built.toLocaleString(undefined, { weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }))}.
      The last week of the regular season is still on <a class="red" href="race.html">the Playoff Race page</a>.</p></section>`;
  }

  function render(db) {
    D = db;
    T = Object.fromEntries(db.teams.map((t) => [t.team_id, t]));
    $("#app").innerHTML = `<div class="rc pl-page">${hero()}${how()}${bracket()}${odds()}${season()}${wl()}${rankings()}${numbers()}${sacco()}${method()}
      ${hasNU() ? NU.endband({ last_updated: db.built_at }) : ""}</div>`;
    const h = location.hash.slice(1);
    if (h) { const el = document.getElementById(h); if (el) setTimeout(() => el.scrollIntoView(), 60); }
  }

  fetch("data/bracket.json", { cache: "no-store" })
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(render)
    .catch(() => { $("#app").innerHTML = `<p class="empty pad">The playoff page is not built yet. Check back Tuesday.</p>`; });
})();
