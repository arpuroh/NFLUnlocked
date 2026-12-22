#!/usr/bin/env python3
"""
NFL Unlocked — the playoffs page (weeks 15-17).

Reads the final regular-season standings and every weekly score from
data/current.json, preseason ranks and season lines from data/week<last>.json,
all-time records from data/trophy.json and data/rivalries.json, and the
Week 15 Yahoo projections and lineup holes from
data/weeks/<season>-wk15-preview.json. Writes data/bracket.json:

  * the bracket: six seeds, two byes, no reseeding (1 meets the 4/5 winner,
    2 meets the 3/6 winner), with Week 15 projections and win odds
  * title / final / semifinal odds from 100,000 simulated brackets
  * the Sacco Bowl: 12 v 13 in Week 15, the loser meets 14 over Weeks 16-17,
    lower two-week total takes the Sacco
  * the season in numbers: risers and fallers against the preseason model,
    luck, lineup tax, best and worst weeks, bargains and money pits

Prose lives in scripts/playoff_notes.py. Every sentence that quotes a number
carries a CHECK against the data here, so a stale line stops the build.

Model: a team's form is 65% its season average and 35% its last four weeks.
Week 15 is 60% Yahoo's projection (after fixing obvious holes: a starter
projected for zero gets the best bench option or a waiver-line pickup) and 40%
form. Weeks 16 and 17 are form only. Every score is normal with a 22-point
spread, the pooled week-to-week spread of a 2026 team. Playoff games are
head-to-head only; the median game ends with the regular season.

Usage:  python3 scripts/build_playoffs.py
"""
import json
import math
import random
import statistics as st
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))

SD = 22.0
PROJ_W = 0.6
FORM_RECENT = 0.35
SIMS = 100000
random.seed(15)


def pct(n, d=SIMS):
    return round(100.0 * n / d, 1)


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


REG = 14          # last regular-season week; the bracket is Weeks 15-17


def main():
    cur = json.loads((DATA / "current.json").read_text())
    last = REG                                   # season lines are the regular season's, frozen
    now = cur["week"]                            # latest week on file (14 before the playoffs)
    nxt = now + 1                                # the week this page previews
    played = [w for w in cur["weeks"] if w > REG]
    WK = {w: json.loads((DATA / f"week{w}.json").read_text()) for w in played}
    W = json.loads((DATA / f"week{last}.json").read_text())
    prev = json.loads((DATA / "weeks" / f"{cur['season']}-wk{last + 1:02d}-preview.json").read_text())
    pn = DATA / "weeks" / f"{cur['season']}-wk{nxt:02d}-preview.json"
    prevN = json.loads(pn.read_text()) if nxt > last + 1 and pn.exists() else None
    # results so far: (week, {a, b}) -> winner, and every playoff-week score
    R, SC = {}, {}
    for w, B in WK.items():
        SC[w] = {t["team_id"]: t["points"] for t in B["teams"]}
        for g in B["games"]:
            R[(w, frozenset((g["winner"], g["loser"])))] = g["winner"]
    trophy = json.loads((DATA / "trophy.json").read_text())
    riv = json.loads((DATA / "rivalries.json").read_text())
    pairings = json.loads((DATA / "weeks" / f"{cur['season']}-pairings.json").read_text())

    tid = lambda key: key.split(".")[-1]
    T = {t["team_id"]: dict(t) for t in cur["teams"]}
    WT = {t["team_id"]: t for t in W["teams"]}
    PR = {p["team_id"]: p for p in W["power_rankings"]}
    CPR = {p["team_id"]: p for p in cur["power_rankings"]}

    # ── every weekly score
    S = defaultdict(dict)
    games = []
    for m in cur["matchups"]:
        if m["week"] > last:
            continue
        a, b = m["teams"]
        games.append({"week": m["week"], "a": tid(a["team_key"]), "pa": a["points"],
                      "b": tid(b["team_key"]), "pb": b["points"]})
        for t in m["teams"]:
            S[tid(t["team_key"])][m["week"]] = t["points"]
    for k, t in T.items():
        sc = [S[k][w] for w in sorted(S[k])]
        t["avg"] = round(st.mean(sc), 2)
        t["last4"] = round(st.mean(sc[-4:]), 2)
        t["high"] = max(sc)
        t["low"] = min(sc)
        t["form"] = round((1 - FORM_RECENT) * t["avg"] + FORM_RECENT * t["last4"], 2)
        t["scores"] = sc

    # ── seeds: record, then points for (Yahoo's bracket agrees, read 2026-12-15)
    order = sorted(T, key=lambda k: (-T[k]["wins"], -T[k]["points_for"]))
    for i, k in enumerate(order):
        T[k]["seed"] = i + 1
    seed = {T[k]["seed"]: k for k in T}
    for g in prev["games"]:
        assert [T[g["a"]]["seed"], T[g["b"]]["seed"]] == g["seeds"], ("seed mismatch", g)

    # ── Week 15 projection, holes fixed
    proj = {k: float(v) for k, v in prev["projections"].items()}
    fixed = dict(proj)
    for k, al in prev["alerts"].items():
        fixed[k] = round(proj[k] + sum(a["fix_proj"] - a["proj"] for a in al), 2)
    mu15 = {k: round(PROJ_W * fixed[k] + (1 - PROJ_W) * T[k]["form"], 2) if k in fixed else T[k]["form"] for k in T}
    form = {k: T[k]["form"] for k in T}
    fixedN, muN = {}, {}
    if prevN:
        for k, v in prevN["projections"].items():
            fixedN[k] = round(float(v) + sum(a["fix_proj"] - a["proj"] for a in prevN["alerts"].get(k, [])), 2)
            muN[k] = round(PROJ_W * fixedN[k] + (1 - PROJ_W) * T[k]["form"], 2)

    def mu(w, k):
        if w == last + 1:
            return mu15[k]
        if w == nxt and k in muN:
            return muN[k]
        return form[k]

    def play(w, a, b):
        won = R.get((w, frozenset((a, b))))
        if won:
            return won
        return a if g(mu(w, a)) > g(mu(w, b)) else b

    def score(w, k):
        return SC[w][k] if w in SC else g(mu(w, k))

    # ── simulate the bracket and the Sacco
    g = lambda mu: random.gauss(mu, SD)
    semis = defaultdict(int); final = defaultdict(int); title = defaultdict(int)
    finals = defaultdict(int); semi_opp = defaultdict(lambda: defaultdict(int))
    qf_win = defaultdict(int)
    sacco = defaultdict(int); sacco_bowl = defaultdict(int)
    s1, s2, s3, s4, s5, s6 = (seed[i] for i in range(1, 7))
    b12, b13, b14 = seed[12], seed[13], seed[14]
    for _ in range(SIMS):
        w45 = play(last + 1, s4, s5)
        w36 = play(last + 1, s3, s6)
        qf_win[w45] += 1; qf_win[w36] += 1
        semi_opp[s1][w45] += 1; semi_opp[s2][w36] += 1
        for k in (s1, s2, w45, w36):
            semis[k] += 1
        fa = play(last + 2, s1, w45)
        fb = play(last + 2, s2, w36)
        final[fa] += 1; final[fb] += 1
        finals[tuple(sorted((fa, fb), key=lambda k: T[k]["seed"]))] += 1
        champ = play(last + 3, fa, fb)
        title[champ] += 1
        # Sacco: 12 v 13 by score in week 15, the loser plays 14 on two-week total
        loser = b12 if score(last + 1, b12) < score(last + 1, b13) else b13
        sacco_bowl[loser] += 1
        a2 = score(last + 2, loser) + score(last + 3, loser)
        c2 = score(last + 2, b14) + score(last + 3, b14)
        sacco[loser if a2 < c2 else b14] += 1

    # ── all-time context
    people = {p["manager"]: p for p in trophy["people"]}
    pairs = {frozenset((p["a"], p["b"])): p for p in riv["pairs"]}

    def series(ka, kb):
        ma, mb = T[ka]["manager"], T[kb]["manager"]
        p = pairs.get(frozenset((ma, mb)))
        if not p:
            return None
        aw, bw = (p["aw"], p["bw"]) if p["a"] == ma else (p["bw"], p["aw"])
        return {"games": p["games"], "a_wins": aw, "b_wins": bw, "streak": p["streak"]}

    def met(ka, kb):
        out = []
        for gm in games:
            if {gm["a"], gm["b"]} == {ka, kb}:
                pa, pb = (gm["pa"], gm["pb"]) if gm["a"] == ka else (gm["pb"], gm["pa"])
                out.append({"week": gm["week"], "a": pa, "b": pb})
        return out

    def team_out(k):
        t = T[k]; w = WT[k]; p = people.get(t["manager"], {})
        s = w["season"]
        return {
            "team_id": k, "team_key": t["team_key"], "name": t["name"], "manager": t["manager"],
            "logo": t["logo"], "seed": t["seed"], "wins": t["wins"], "losses": t["losses"],
            "points_for": t["points_for"], "points_against": t["points_against"],
            "avg": t["avg"], "last4": t["last4"], "high": t["high"], "low": t["low"], "form": t["form"],
            "h2h": s["h2h"], "vs_median": s["vs_median"], "all_play": s["all_play"],
            "optimal_record": s["optimal_record"], "lineup_tax": s["lineup_tax"], "regret": s["regret"],
            "luck": s["luck"], "pre_rank": w["pre_rank"], "power_rank": PR[k]["rank"],
            "power_score": PR[k]["score"], "blurb": CPR[k]["blurb"], "faab_left": t["faab_balance"],
            "moves": t["moves"], "streak": t["streak"],
            "titles": p.get("titles", []), "runner_ups": p.get("runner_ups", []),
            "playoffs_before": p.get("playoffs", 0), "seasons_before": p.get("seasons", 0),
            "proj15": proj.get(k), "proj15_fixed": fixed.get(k), "mu15": mu15[k],
            "p_qf": pct(qf_win[k]) if T[k]["seed"] >= 3 and T[k]["seed"] <= 6 else None,
            "p_semis": pct(semis[k]), "p_final": pct(final[k]), "p_title": pct(title[k]),
            "p_sacco_bowl": pct(sacco_bowl[k]) if T[k]["seed"] in (12, 13) else (100.0 if T[k]["seed"] == 14 else 0.0),
            "p_sacco": pct(sacco[k]),
            "scores": t["scores"],
        }

    teams = [team_out(k) for k in order]
    by = {t["team_id"]: t for t in teams}

    import playoff_notes as N

    def result(w, a, b):
        won = R.get((w, frozenset((a, b))))
        return {"a": SC[w][a], "b": SC[w][b], "winner": won} if won else None

    def qf(a, b):
        mu_a, mu_b = mu15[a], mu15[b]
        return {
            "round": "Quarterfinal", "week": last + 1, "a": a, "b": b,
            "proj_a": proj[a], "proj_b": proj[b], "fixed_a": fixed[a], "fixed_b": fixed[b],
            "p_a": round(100 * phi((mu_a - mu_b) / (SD * math.sqrt(2))), 1),
            "alerts_a": prev["alerts"].get(a, []), "alerts_b": prev["alerts"].get(b, []),
            "series": series(a, b), "met": met(a, b), "result": result(last + 1, a, b),
        }

    quarter = [qf(s4, s5), qf(s3, s6)]
    semi = []
    for top, (x, y) in ((s1, (s4, s5)), (s2, (s3, s6))):
        known = R.get((last + 1, frozenset((x, y))))
        opps = []
        for o in ((known,) if known else (x, y)):
            w = last + 2
            o_out = {"team_id": o, "p": pct(semi_opp[top][o]),
                     "p_top": round(100 * phi((mu(w, top) - mu(w, o)) / (SD * math.sqrt(2))), 1),
                     "series": series(top, o), "met": met(top, o)}
            if known and prevN and nxt == w:
                o_out.update(proj_top=prevN["projections"].get(top), proj_opp=prevN["projections"].get(o),
                             fixed_top=fixedN.get(top), fixed_opp=fixedN.get(o),
                             alerts_top=prevN["alerts"].get(top, []), alerts_opp=prevN["alerts"].get(o, []))
            opps.append(o_out)
        semi.append({"round": "Semifinal", "week": last + 2, "top": top, "opps": opps,
                     "result": result(last + 2, top, known) if known else None})
    fin = [{"a": a, "b": b, "p": pct(n)} for (a, b), n in sorted(finals.items(), key=lambda x: -x[1])]

    # ── the season in numbers
    pre_sorted = sorted(teams, key=lambda t: t["pre_rank"] - t["seed"])
    risers = sorted(teams, key=lambda t: t["seed"] - t["pre_rank"])
    weekly = sorted(((p, k, w) for k in S for w, p in S[k].items()), reverse=True)
    blow = sorted(games, key=lambda x: -abs(x["pa"] - x["pb"]))
    close = sorted(games, key=lambda x: abs(x["pa"] - x["pb"]))

    def gm(x):
        wn, ln = (x["a"], x["b"]) if x["pa"] > x["pb"] else (x["b"], x["a"])
        return {"week": x["week"], "winner": wn, "loser": ln, "wp": max(x["pa"], x["pb"]),
                "lp": min(x["pa"], x["pb"]), "margin": round(abs(x["pa"] - x["pb"]), 2)}

    numbers = {
        "high": [{"pts": p, "team_id": k, "week": w} for p, k, w in weekly[:3]],
        "low": [{"pts": p, "team_id": k, "week": w} for p, k, w in weekly[-3:][::-1]],
        "blowouts": [gm(x) for x in blow[:3]],
        "closest": [gm(x) for x in close[:3]],
        "bargains": W.get("season_bargains", [])[:5],
        "money_pits": W.get("season_money_pits", [])[:5],
        "league_avg": round(st.mean(p for p, _, _ in weekly), 2),
    }

    sacco_scores = {w: {k: SC[w][k] for k in (b12, b13, b14)} for w in SC}
    ctx = {"T": by, "quarter": quarter, "semi": semi, "fin": fin, "numbers": numbers, "seed": seed,
           "SC": SC, "sacco_scores": sacco_scores}
    errors = []
    for name, block in N.blocks():
        for item in block:
            for c in item.get("checks", []):
                try:
                    ok = c(ctx)
                except Exception:
                    ok = False
                if not ok:
                    errors.append(f"{name}: {item.get('title') or item.get('text', '')[:60]}")
    if errors and "--probe" in sys.argv:
        for t in teams:
            print(t["seed"], t["manager"], "semis", t["p_semis"], "final", t["p_final"], "title", t["p_title"],
                  "bowl", t["p_sacco_bowl"], "sacco", t["p_sacco"], "form", t["form"], "last4", t["last4"])
        print(json.dumps(semi, default=str)[:3000]); print(fin[:6]); print("\n".join(errors)); sys.exit(1)
    if errors:
        print("STALE PROSE — fix scripts/playoff_notes.py:")
        for e in errors:
            print("  ", e)
        sys.exit(1)
    strip = lambda block: [{k: v for k, v in it.items() if k != "checks"} for it in block]

    out = {
        "season": cur["season"], "week": nxt, "after_week": now,
        "built_at": datetime.now(timezone.utc).isoformat(),
        "headline": N.HEADLINE, "kicker": N.KICKER, "lede": N.LEDE,
        "format": N.FORMAT, "dates": N.DATES,
        "method": (f"{SIMS:,} simulated brackets. A team's form is 65% its season average and 35% its last four weeks. "
                   f"Week {nxt} is 60% Yahoo's projection, after fixing the obvious holes (a starter projected for zero "
                   "gets the best bench option or a waiver-line pickup), and 40% form; later weeks are form only. "
                   + (f"Results through Week {now} are final. " if played else "")
                   + "Every score gets a 22-point spread, which is how much a 2026 team swings week to week. "
                   "Yahoo projections and lineups as of Tuesday morning."),
        "teams": teams,
        "quarterfinals": quarter, "semifinals": semi, "finals": fin[:6],
        "sacco": {"play_in": [seed[12], seed[13]], "waiting": seed[14], "note": N.SACCO,
                  "scores": sacco_scores},
        "consolation": N.CONSOLATION,
        "favorites": strip(N.FAVORITES),
        "story": strip(N.STORY),
        "winners": strip(N.WINNERS), "losers": strip(N.LOSERS),
        "numbers": numbers,
    }
    (DATA / "bracket.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(f"wrote data/bracket.json · {SIMS:,} sims")
    for t in teams:
        print(f"  {t['seed']:>2} {t['name'][:24]:24} {t['wins']}-{t['losses']} form {t['form']:6} mu15 {t['mu15']:6} "
              f"semis {t['p_semis']:5} final {t['p_final']:5} title {t['p_title']:5} sacco {t['p_sacco']:5}")
    for q in quarter:
        print("  QF", by[q["a"]]["name"], q["p_a"], "v", by[q["b"]]["name"], q["fixed_a"], q["fixed_b"], q["series"], q["met"])
    for s in semi:
        print("  SF", by[s["top"]]["name"], [(by[o["team_id"]]["name"], o["p"], o["p_top"], o["series"], o["met"]) for o in s["opps"]])
    print("  finals", [(by[f["a"]]["manager"], by[f["b"]]["manager"], f["p"]) for f in fin[:6]])
    print("  numbers", json.dumps({k: v for k, v in numbers.items() if k in ("high", "low", "blowouts", "closest")}))


if __name__ == "__main__":
    main()
