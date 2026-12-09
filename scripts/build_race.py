#!/usr/bin/env python3
"""
NFL Unlocked — the playoff race (final regular-season week).

Reads the standings and every weekly score from data/current.json, plus the
coming week's pairings, Yahoo projections and lineups from
data/weeks/<season>-wk<NN>-preview.json, and writes data/race.json:

  * exact status for every team (clinched / alive / eliminated), from all
    50,304 ways the last week can land (seven head-to-head results and which
    seven teams clear the median), with points-for as the only unknown
  * playoff odds, seed odds and Sacco Bowl odds from a Monte Carlo of the week
  * title odds from simulating the bracket (weeks 15-17) on season form
  * leverage: how much each game moves each bubble team's odds
  * lineup alerts: empty slots, starters projected for zero, hurt starters
    with a healthier option on the bench

Prose (clinch scenarios in words, the headline) lives in scripts/race_notes.py
and is checked against the enumeration, so a stale sentence fails the build.

League rules (Yahoo settings page, checked 2026-12-08): six teams make it,
weeks 15-17, no reseeding, seeds by record then points for. Every team also
plays the median each week, so a week is 2-0, 1-1 or 0-2. The bottom three
seeds play the Sacco Bowl: 12 v 13 in week 15, the loser meets 14 over weeks
16-17, lower two-week total takes the Sacco.

Usage:  python3 scripts/build_race.py
"""
import itertools
import json
import math
import random
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))

FIELD = 6
SD = 22.0          # pooled week-to-week SD of a team's score, 2026 weeks 1-13
PROJ_W = 0.6       # weight on Yahoo's projection for the coming week
SIMS = 40000
random.seed(14)


def load():
    cur = json.loads((DATA / "current.json").read_text())
    wk = cur["week"] + 1
    prev = json.loads((DATA / "weeks" / f"{cur['season']}-wk{wk:02d}-preview.json").read_text())
    return cur, prev


def team_scores(cur):
    S = defaultdict(dict)
    for m in cur["matchups"]:
        for t in m["teams"]:
            S[t["team_key"].split(".")[-1]][m["week"]] = t["points"]
    return S


ELIG = {"QB": {"QB"}, "RB": {"RB"}, "WR": {"WR"}, "TE": {"TE"}, "W/R/T": {"RB", "WR", "TE"},
        "K": {"K"}, "DEF": {"DEF"}, "D": {"LB", "IDP", "DB", "DL"}}
# what an unowned player at the slot is worth in a typical week (2026 waiver line, rounded)
WAIVER = {"QB": 14.0, "RB": 6.0, "WR": 6.0, "TE": 5.0, "W/R/T": 6.0, "K": 7.0, "DEF": 6.0, "D": 5.0}


def fix_lineup(t):
    """Projection if the manager fixes the obvious: an empty slot or a starter projected
    for zero gets the best healthy bench player who fits, else a waiver-line pickup."""
    used, fixes, total = set(), [], 0.0
    for s in t["starters"]:
        p = s["proj"] or 0.0
        if p > 0:
            total += p
            continue
        cands = [b for b in t["bench"] if b["slot"] != "IR" and b.get("pos") in ELIG[s["slot"]]
                 and (b["proj"] or 0) > 0 and b["name"] not in used]
        best = max(cands, key=lambda b: b["proj"], default=None)
        if best and best["proj"] >= WAIVER[s["slot"]] * 0.75:
            used.add(best["name"])
            total += best["proj"]
            fixes.append({"slot": s["slot"], "out": s["name"], "in": best["name"], "proj": best["proj"]})
        else:
            total += WAIVER[s["slot"]]
            fixes.append({"slot": s["slot"], "out": s["name"], "in": None, "proj": WAIVER[s["slot"]]})
    return round(total, 2), fixes


def seeds(W, PF):
    return sorted(W, key=lambda k: (-W[k], -PF[k]))


def enumerate_week(W, games):
    """Every legal outcome: per game a winner and who cleared the median.
    A loser can only clear the median if the winner did too; exactly seven clear."""
    states = [(w, wa, la) for w in (0, 1) for wa, la in ((1, 0), (1, 1), (0, 0))]
    out = []
    for cfg in itertools.product(states, repeat=len(games)):
        add, above, hw, med = {}, 0, {}, {}
        for (a, b), (w, wa, la) in zip(games, cfg):
            win, lose = (a, b) if w == 0 else (b, a)
            add[win], add[lose] = 1 + wa, la
            hw[win], hw[lose] = 1, 0
            med[win], med[lose] = wa, la
            above += wa + la
        if above != len(games):
            continue
        out.append(({k: W[k] + add[k] for k in W}, hw, med))
    return out


def klass(fw, k, cut):
    better = sum(1 for j in fw if fw[j] > fw[k])
    tied = sum(1 for j in fw if fw[j] == fw[k] and j != k)
    if better + tied < cut:
        return "in"
    if better >= cut:
        return "out"
    return "tie"


def main():
    cur, prev = load()
    T = {t["team_id"]: t for t in cur["teams"]}
    W = {k: t["wins"] for k, t in T.items()}
    PF = {k: t["points_for"] for k, t in T.items()}
    n = len(T)
    S = team_scores(cur)
    P = prev["teams"]
    games = []
    for k, t in P.items():
        g = tuple(sorted((k, t["opp"]), key=int))
        if g not in games:
            games.append(g)
    games.sort(key=lambda g: min(W[g[0]], W[g[1]]) * 0 + -max(W[g[0]], W[g[1]]))

    # ── exact status ─────────────────────────────────────────
    outs = enumerate_week(W, games)
    status = {}
    for k in T:
        c = defaultdict(int)
        lo = defaultdict(int)
        for fw, _, _ in outs:
            c[klass(fw, k, FIELD)] += 1
            # bottom three = Sacco Bowl; "in" here means safe from it
            lo[klass(fw, k, n - 3)] += 1
        if c["in"] == len(outs):
            st = "clinched"
        elif c["out"] == len(outs):
            st = "eliminated"
        else:
            st = "alive"
        if lo["in"] == len(outs):
            sacco = "safe"
        elif lo["out"] == len(outs):
            sacco = "locked"
        else:
            sacco = "alive"
        # can this team still finish 1st/2nd (bye)?
        bye = defaultdict(int)
        for fw, _, _ in outs:
            bye[klass(fw, k, 2)] += 1
        status[k] = {"playoffs": st, "sacco": sacco,
                     "bye": "clinched" if bye["in"] == len(outs) else "eliminated" if bye["out"] == len(outs) else "alive",
                     "max_wins": max(fw[k] for fw, _, _ in outs), "min_wins": min(fw[k] for fw, _, _ in outs)}

    # top seed locks
    for k in T:
        pass

    # ── the notes, checked against the enumeration ───────────
    import race_notes as N
    errors = []
    for chk in getattr(N, "CHECKS", []):
        name, fn = chk
        for fw, hw, med in outs:
            ok = fn(fw, hw, med, PF, lambda k: klass(fw, k, FIELD))
            if ok is False:
                errors.append(name)
                break
    if errors:
        print("  race_notes CHECKS failed:", ", ".join(errors))
        return 1

    # ── Monte Carlo of the week ──────────────────────────────
    mean = {k: sum(S[k].values()) / len(S[k]) for k in T}
    fixed = {k: fix_lineup(P[k]) for k in T}
    mu = {k: PROJ_W * fixed[k][0] + (1 - PROJ_W) * mean[k] for k in T}
    recent = {k: [S[k][w] for w in sorted(S[k])][-6:] for k in T}
    form = {k: 0.5 * mean[k] + 0.5 * sum(recent[k]) / len(recent[k]) for k in T}

    po = defaultdict(int); seedc = defaultdict(lambda: [0] * n); h2h = defaultdict(int)
    title = defaultdict(int); final = defaultdict(int); sacco = defaultdict(int)
    lev = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))  # game -> team -> [in|a, n|a, in|b, n|b]
    sacco_lev = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))
    med_line = []
    for _ in range(SIMS):
        sc = {k: random.gauss(mu[k], SD) for k in T}
        line = sorted(sc.values(), reverse=True)
        m = (line[n // 2 - 1] + line[n // 2]) / 2
        med_line.append(m)
        fw = dict(W); fp = dict(PF)
        wins = {}
        for a, b in games:
            w = a if sc[a] > sc[b] else b
            wins[(a, b)] = w
            fw[w] += 1
            h2h[w] += 1
        for k in T:
            fw[k] += sc[k] > m
            fp[k] += sc[k]
        order = seeds(fw, fp)
        for i, k in enumerate(order):
            seedc[k][i] += 1
        made = set(order[:FIELD])
        bottom = set(order[-3:])
        for k in made:
            po[k] += 1
        for g in games:
            side = 0 if wins[g] == g[0] else 2
            for k in T:
                lev[g][k][side] += k in made
                lev[g][k][side + 1] += 1
                sacco_lev[g][k][side] += k in bottom
                sacco_lev[g][k][side + 1] += 1
        # ── the bracket: 3v6, 4v5; 1 v (4/5), 2 v (3/6); no reseeding
        g = lambda k: random.gauss(form[k], SD)
        s1, s2, s3, s4, s5, s6 = order[:6]
        w36 = s3 if g(s3) > g(s6) else s6
        w45 = s4 if g(s4) > g(s5) else s5
        f1 = s1 if g(s1) > g(w45) else w45
        f2 = s2 if g(s2) > g(w36) else w36
        final[f1] += 1; final[f2] += 1
        title[f1 if g(f1) > g(f2) else f2] += 1
        # ── the Sacco Bowl
        b12, b13, b14 = order[-3], order[-2], order[-1]
        loser = b12 if g(b12) < g(b13) else b13
        sacco[loser if g(loser) + g(loser) < g(b14) + g(b14) else b14] += 1

    pct = lambda x: round(100 * x / SIMS, 1)
    teams = []
    for k in seeds(W, PF):
        t = T[k]
        teams.append({
            "team_id": k, "team_key": t["team_key"], "name": t["name"], "manager": t["manager"],
            "logo": t.get("logo"), "wins": W[k], "losses": t["losses"], "points_for": PF[k],
            "seed_now": seeds(W, PF).index(k) + 1,
            **status[k],
            "proj": P[k]["proj"], "proj_fixed": fixed[k][0], "fixes": fixed[k][1], "mu": round(mu[k], 1), "season_avg": round(mean[k], 1),
            "opp": P[k]["opp"],
            "p_playoffs": pct(po[k]), "p_win": pct(h2h[k]),
            "p_seed": [pct(x) for x in seedc[k]],
            "p_final": pct(final[k]), "p_title": pct(title[k]),
            "p_sacco_bowl": pct(sum(seedc[k][-3:])), "p_sacco": pct(sacco[k]),
        })
    byid = {t["team_id"]: t for t in teams}

    gout = []
    for a, b in games:
        sw = []
        for k in T:
            ia, na, ib, nb = lev[(a, b)][k]
            if na and nb:
                d = 100 * (ia / na - ib / nb)
                if abs(d) >= 1:
                    sw.append({"team_id": k, "if_a": round(100 * ia / na, 1), "if_b": round(100 * ib / nb, 1)})
            ia, na, ib, nb = sacco_lev[(a, b)][k]
            if na and nb and abs(100 * (ia / na - ib / nb)) >= 3:
                byid[k].setdefault("_s", []).append((a, b))
        sw.sort(key=lambda x: -abs(x["if_a"] - x["if_b"]))
        stake = sum(abs(x["if_a"] - x["if_b"]) for x in sw)
        gout.append({"a": a, "b": b, "proj_a": P[a]["proj"], "proj_b": P[b]["proj"],
                     "p_a": byid[a]["p_win"], "p_b": byid[b]["p_win"], "swing": sw, "stakes": round(stake, 1),
                     "note": N.GAMES.get((a, b)) or N.GAMES.get((b, a), "")})
    gout.sort(key=lambda g: -g["stakes"])
    for t in teams:
        t.pop("_s", None)

    # ── lineup alerts ────────────────────────────────────────
    alerts = []
    for k, t in P.items():
        for s in t["starters"]:
            if s["name"] == "(Empty)":
                alerts.append({"team_id": k, "kind": "empty", "slot": s["slot"],
                               "text": f"Empty {s['slot']} slot"})
            elif (s["proj"] or 0) == 0:
                alerts.append({"team_id": k, "kind": "zero", "slot": s["slot"], "player": s["name"],
                               "text": f"{s['name']} ({s['nfl']}{', ' + s['inj'] if s['inj'] else ''}) is projected for 0.00"})
            elif s["inj"] in ("O", "IR", "D", "SUSP"):
                alerts.append({"team_id": k, "kind": "hurt", "slot": s["slot"], "player": s["name"],
                               "text": f"{s['name']} is listed {s['inj']}"})
    for a in alerts:
        a["stakes"] = byid[a["team_id"]]["playoffs"] == "alive" or byid[a["team_id"]]["sacco"] == "alive"
    alerts.sort(key=lambda a: (not a["stakes"], int(a["team_id"])))

    out = {
        "season": cur["season"], "week": prev["week"], "after_week": cur["week"],
        "built_at": datetime.now(timezone.utc).isoformat(),
        "field": FIELD, "teams_n": n,
        "format": N.FORMAT,
        "headline": N.HEADLINE, "kicker": N.KICKER,
        "projected_median": prev.get("projected_median"),
        "sim_median": round(sorted(med_line)[len(med_line) // 2], 1),
        "outcomes": len(outs), "sims": SIMS,
        "method": N.METHOD.format(sims=f"{SIMS:,}", outcomes=f"{len(outs):,}", sd=int(SD), w=int(PROJ_W * 100)),
        "teams": teams, "games": gout, "scenarios": N.SCENARIOS, "sacco_note": N.SACCO,
        "alerts": alerts,
        "lineups": P,
    }
    (DATA / "race.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"  {len(outs)} outcomes, {SIMS} sims")
    for t in teams:
        print(f"  {t['seed_now']:>2} {t['name'][:22]:22} {t['wins']}-{t['losses']} {t['playoffs']:10} {t['sacco']:6} "
              f"po {t['p_playoffs']:5}  title {t['p_title']:5}  sacco {t['p_sacco']:5}  mu {t['mu']}")
    for g in gout:
        print(f"  {T[g['a']]['name'][:14]} v {T[g['b']]['name'][:14]}  stakes {g['stakes']}  "
              + "; ".join(f"{T[s['team_id']]['name'][:10]} {s['if_a']}/{s['if_b']}" for s in g["swing"][:4]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
