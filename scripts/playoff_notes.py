"""
Prose for the playoffs page (data/bracket.json, built by scripts/build_playoffs.py).

Every item that quotes a number carries `checks`: small predicates over the build's
context. If the data moves (a stat correction, a rebuild with new projections) and a
sentence stops being true, the build prints it and exits, so nothing stale ships.

Team ids: 2 A dad (Barrett), 10 Leo the Cleo (Chris), 1 Hail Mary (Andrew),
5 The Asshouse Always Wins (Tom), 4 Kim Jong Nate (Nathan), 6 Bend The Knee (Darrius),
11 Miley (Greg M), 14 The Injured Reserved (Greg IR), 12 ShakeNBake (Abhishek),
9 Whole Milk (Anuj), 8 Mac Daddy (Maclane), 3 Good Will Hunting (Will),
7 FreeGucci (Nishil), 13 Fwamming Gwaggon (Jon).
"""


def t(c, k):
    return c["T"][k]


def near(a, b, tol=0.6):
    return abs(a - b) <= tol


def playoff(c):
    return [x for x in c["T"].values() if x["seed"] <= 6]


def rank_by(c, key, k, pool=None, reverse=True):
    pool = pool if pool is not None else list(c["T"].values())
    s = sorted(pool, key=lambda x: x[key], reverse=reverse)
    return [x["team_id"] for x in s].index(k) + 1


def qf(c, a):
    return next(q for q in c["quarter"] if q["a"] == a or q["b"] == a)


def semi_p(c, top, opp):
    s = next(s for s in c["semi"] if s["top"] == top)
    return next(o for o in s["opps"] if o["team_id"] == opp)


HEADLINE = "Barrett Against The Field Is 59 to 41."
KICKER = ("(Preseason 10th. Now 26-2, 14-0 against the median and 146.5 a week. "
          "The 6 seed is the second-best team in the bracket, and the 2 seed has never played a playoff game.)")
LEDE = ("Fourteen weeks are done and six teams are left. Barrett scored more than anybody, lost twice, and gets a week off. "
        "Chris finished last on Yahoo in 2024 and 2025 and is now the 2 seed. Darrius got in at 14-14 on points and is "
        "a 64% favourite in his first game. Greg (Miley) won five straight and missed by fourteen cents. "
        "The preseason No. 1 is the 14 seed. Here is how the next three weeks work, who should win, and who already lost.")
LEDE_CHECKS = [
    lambda c: t(c, "2")["pre_rank"] == 10 and t(c, "2")["seed"] == 1,
    lambda c: t(c, "2")["wins"] == 26 and t(c, "2")["losses"] == 2,
    lambda c: t(c, "2")["vs_median"] == "14-0" and near(t(c, "2")["avg"], 146.5, 0.05),
    lambda c: 58.5 <= t(c, "2")["p_title"] < 59.5,
    lambda c: rank_by(c, "form", "6", playoff(c)) == 2 and t(c, "6")["seed"] == 6,
    lambda c: t(c, "10")["playoffs_before"] == 0 and t(c, "10")["seed"] == 2,
    lambda c: 63.5 <= 100 - qf(c, "6")["p_a"] < 65.5,
    lambda c: t(c, "13")["pre_rank"] == 1 and t(c, "13")["seed"] == 14,
    lambda c: sum(1 for x in c["T"].values() if x["points_for"] > t(c, "2")["points_for"]) == 0,
]

DATES = [
    {"week": 15, "dates": "Dec 15 – 21", "round": "Quarterfinals", "what": "3 v 6 and 4 v 5. Barrett and Chris on byes."},
    {"week": 16, "dates": "Dec 22 – 28", "round": "Semifinals", "what": "1 v the 4/5 winner. 2 v the 3/6 winner."},
    {"week": 17, "dates": "Dec 29 – Jan 4", "round": "The Final", "what": "One game for the title. Sacco Bowl decided the same week."},
]

FORMAT = [
    {"title": "Six of fourteen, three weeks",
     "text": "Weeks 15, 16 and 17. Seeds went by record, then points for, which is how Darrius (14-14, 1,905.78) got the 6 seed over Greg (Miley) (14-14, 1,708.72)."},
    {"title": "Byes for the top two",
     "text": "Barrett and Chris sit out Week 15. Whatever they score this week counts for nothing. Their first game is the semifinal."},
    {"title": "No reseeding",
     "text": "The bracket is fixed. The 1 seed gets the 4/5 winner and the 2 seed gets the 3/6 winner, whoever wins. So if Darrius wins as the 6, he goes to Chris, not Barrett."},
    {"title": "No median game",
     "text": "The median ended with the regular season. Playoff games are one head-to-head game a week. Win and move on, lose and you are done."},
    {"title": "Everybody else",
     "text": "Seeds 7 to 12 play Yahoo's consolation bracket for nothing in particular. Seeds 12, 13 and 14 play the Sacco Bowl, which is very much for something."},
]
FORMAT_CHECKS = [
    lambda c: t(c, "6")["wins"] == t(c, "11")["wins"] == 14 and near(t(c, "6")["points_for"], 1905.78, 0.005)
    and near(t(c, "11")["points_for"], 1708.72, 0.005),
]

SACCO = ("Will (12) and Nishil (13) play each other in Week 15. The loser meets Jon (14) over Weeks 16 and 17, and the lower "
         "two-week total takes the Sacco. Jon is 5-23 and has the three lowest scores of the season, so the model gives him 82%. "
         "Nishil has three titles (2017, 2022, 2024) and is 9-19. Will's Week 15 score also counts in his Yahoo consolation game against Abhishek.")
SACCO_CHECKS = [
    lambda c: c["seed"][12] == "3" and c["seed"][13] == "7" and c["seed"][14] == "13",
    lambda c: 81 <= t(c, "13")["p_sacco"] < 83,
    lambda c: [x["team_id"] for x in c["numbers"]["low"]] == ["13", "13", "13"],
    lambda c: t(c, "7")["titles"] == [2017, 2022, 2024] and t(c, "7")["wins"] == 9 and t(c, "7")["losses"] == 19,
    lambda c: t(c, "13")["wins"] == 5 and t(c, "13")["losses"] == 23,
]

CONSOLATION = {
    "note": "Yahoo's consolation bracket, seeds 7 to 12. Week 15 projections.",
    "games": [["12", "3"], ["8", "9"]],
    "byes": ["11", "14"],
}

FAVORITES = [
    {"team_id": "2", "tag": "The favourite",
     "for": "146.5 points a week, more than ten clear of anybody else. Lost two head-to-head games all season, one of them by 0.46. Never lost to the median. His last four weeks average 153.0.",
     "against": "Fantasy playoffs are one game at a time and a team swings 22 points week to week. He has not won a title since 2011 and has lost three finals since (2014, 2019, 2023).",
     "checks": [lambda c: near(t(c, "2")["avg"], 146.5, 0.05),
                lambda c: t(c, "2")["avg"] - max(x["avg"] for x in c["T"].values() if x["team_id"] != "2") > 10,
                lambda c: t(c, "2")["h2h"] == "12-2" and c["numbers"]["closest"][0]["margin"] == 0.46
                and c["numbers"]["closest"][0]["loser"] == "2",
                lambda c: near(t(c, "2")["last4"], 153.0, 0.05),
                lambda c: t(c, "2")["titles"] == [2011] and t(c, "2")["runner_ups"] == [2014, 2019, 2023]]},
    {"team_id": "10", "tag": "The bye nobody saw coming",
     "for": "23-5 and the 2 seed. Six seasons in this league, zero playoff games before this one. Finished last on Yahoo in 2024 and 2025.",
     "against": "The luckiest team in the league (+2.69 wins of schedule luck). Last four weeks: 124.5 a week. Started two zeros in Week 14, Gibbs ($73) and Waller. If Darrius wins, Chris is the underdog in his own semifinal.",
     "checks": [lambda c: t(c, "10")["wins"] == 23 and t(c, "10")["playoffs_before"] == 0 and t(c, "10")["seasons_before"] == 6,
                lambda c: rank_by(c, "luck", "10") == 1 and near(t(c, "10")["luck"], 2.69, 0.005),
                lambda c: near(t(c, "10")["last4"], 124.5, 0.05),
                lambda c: semi_p(c, "10", "6")["p_top"] < 50]},
    {"team_id": "6", "tag": "The 6 seed nobody wants",
     "for": "1,905.78 points, second-most in the league. The unluckiest team in the league (−2.54). Best-lineup record 20-8. Projected 128.02 this week to Andrew's 100.91.",
     "against": "Darrius is 1-9 against Andrew, all time, and has lost four straight to him, including Week 5 (150.54 to 138.02). One playoff appearance before this season (2018).",
     "checks": [lambda c: rank_by(c, "points_for", "6") == 2,
                lambda c: rank_by(c, "luck", "6", reverse=False) == 1,
                lambda c: t(c, "6")["optimal_record"] == "20-8",
                lambda c: t(c, "6")["proj15"] == 128.02 and t(c, "1")["proj15"] == 100.91,
                lambda c: qf(c, "6")["series"]["a_wins"] == 9 and qf(c, "6")["series"]["b_wins"] == 1
                and qf(c, "6")["series"]["streak"] == {"who": "Andrew", "n": 4},
                lambda c: qf(c, "6")["met"] == [{"week": 5, "a": 150.54, "b": 138.02}],
                lambda c: t(c, "6")["playoffs_before"] == 1]},
    {"team_id": "1", "tag": "The defending champion",
     "for": "Won it last year as Hail Purdy. Three titles, five runner-ups, twelve playoff trips. Owns Darrius.",
     "against": "Projected 100.91 with Chris Rodriguez Jr. (not active, zero) at flex. Again. Fixed, he is still about 15 behind. Left 206.52 points on his bench this season, most in the league.",
     "checks": [lambda c: t(c, "1")["titles"] == [2018, 2020, 2025] and len(t(c, "1")["runner_ups"]) == 5
                and t(c, "1")["playoffs_before"] == 12,
                lambda c: near(qf(c, "1")["fixed_b"] - qf(c, "1")["fixed_a"], 15, 0.7),
                lambda c: rank_by(c, "regret", "1") == 1 and t(c, "1")["regret"] == 206.52]},
    {"team_id": "5", "tag": "The coin flip",
     "for": "A narrow favourite over Nathan (52%) and beat him in Week 6. Patrick Mahomes cost $3 and has scored 244.64.",
     "against": "Devin Lloyd is out and still in the D slot, and Khalil Shakir (10.44 projected) is on the bench. Win, and the prize is Barrett, who beat him in Week 7.",
     "checks": [lambda c: 51.5 <= qf(c, "5")["p_a"] < 53, lambda c: qf(c, "5")["met"][0]["week"] == 6
                and qf(c, "5")["met"][0]["a"] > qf(c, "5")["met"][0]["b"],
                lambda c: semi_p(c, "2", "5")["met"][0]["week"] == 7 and semi_p(c, "2", "5")["met"][0]["a"] > semi_p(c, "2", "5")["met"][0]["b"]]},
    {"team_id": "4", "tag": "The long shot",
     "for": "9-5 head to head and the second-luckiest team in the league. If he starts CeeDee Lamb over Devaughn Vele, he is the favourite this week.",
     "against": "1,645.02 points, fewest of the six and fewer than six teams that missed. Jayden Daniels (20.19) is on the bench behind Kirk Cousins (17.22). Barrett is 14-4 against him, all time.",
     "checks": [lambda c: t(c, "4")["h2h"] == "9-5" and rank_by(c, "luck", "4") == 2,
                lambda c: qf(c, "4")["fixed_b"] > qf(c, "4")["fixed_a"],
                lambda c: rank_by(c, "points_for", "4", playoff(c)) == 6 and t(c, "4")["points_for"] == 1645.02,
                lambda c: sum(1 for x in c["T"].values() if x["seed"] > 6 and x["points_for"] > t(c, "4")["points_for"]) == 6,
                lambda c: semi_p(c, "2", "4")["series"]["a_wins"] == 14 and semi_p(c, "2", "4")["series"]["b_wins"] == 4]},
]

STORY = [
    {"emoji": "👑", "title": "Preseason 10th, then 26-2",
     "text": "The draft model had Barrett tenth. He scored 2,051.38, beat the median all fourteen weeks and won with a $2 quarterback: Jordan Love, 268.48 points.",
     "checks": [lambda c: t(c, "2")["points_for"] == 2051.38,
                lambda c: any(b["name"] == "Jordan Love" and b["cost"] == 2 and b["team_id"] == "2" and b["pts"] == 268.48
                              for b in c["numbers"]["bargains"])]},
    {"emoji": "🐈", "title": "From last place to a bye",
     "text": "Chris finished last on Yahoo in 2024 and 2025 and had never made the playoffs. He went 23-5. He also had the most schedule luck in the league, and nobody is giving it back.",
     "checks": [lambda c: t(c, "10")["playoffs_before"] == 0, lambda c: rank_by(c, "luck", "10") == 1]},
    {"emoji": "💨", "title": "Fourteen cents",
     "text": "Greg (Miley) won his last five games and still missed. He needed the median in Week 14, scored 117.22, and his best possible lineup would have scored 121.40 against a 121.54 line. He has $90 of FAAB and made 11 moves all season.",
     "checks": [lambda c: t(c, "11")["streak"] == "W5" and t(c, "11")["scores"][-1] == 117.22,
                lambda c: t(c, "11")["faab_left"] == 90 and t(c, "11")["moves"] == 11]},
    {"emoji": "🪑", "title": "Nine wins on the bench",
     "text": "Greg (IR) went 13-15 and missed by one win. Had he started his best lineup every week he would be 22-6. That is the biggest lineup tax in the league by two.",
     "checks": [lambda c: t(c, "14")["wins"] == 13 and t(c, "14")["optimal_record"] == "22-6" and t(c, "14")["lineup_tax"] == 9,
                lambda c: sorted((x["lineup_tax"] for x in c["T"].values()), reverse=True)[1] == 7]},
    {"emoji": "📉", "title": "The preseason No. 1 is the 14 seed",
     "text": "Jon drafted the best team on paper and went 5-23. He owns the three lowest scores of the season (58.36, 68.94, 70.80) and paid $45 for A.J. Brown, who scored 18.30 all year.",
     "checks": [lambda c: t(c, "13")["pre_rank"] == 1,
                lambda c: [x["pts"] for x in c["numbers"]["low"]] == [58.36, 68.94, 70.8],
                lambda c: c["numbers"]["money_pits"][0]["name"] == "A.J. Brown" and c["numbers"]["money_pits"][0]["pts"] == 18.3]},
    {"emoji": "🎟️", "title": "The $3 quarterback club",
     "text": "Brock Purdy ($3), Jordan Love ($2), C.J. Stroud ($1), Jared Goff ($3) and Patrick Mahomes ($3) each scored 244 or more. Four of the five owners finished in the top seven.",
     "checks": [lambda c: [(b["name"], b["cost"]) for b in c["numbers"]["bargains"][:5]] ==
                [("Brock Purdy", 3), ("Jordan Love", 2), ("C.J. Stroud", 1), ("Jared Goff", 3), ("Patrick Mahomes", 3)],
                lambda c: min(b["pts"] for b in c["numbers"]["bargains"][:5]) >= 244,
                lambda c: sum(1 for b in c["numbers"]["bargains"][:5] if t(c, b["team_id"])["seed"] <= 7) == 4]},
]

WINNERS = [
    {"team_id": "2", "title": "Barrett", "stat": "10th → 1st",
     "text": "Nine places better than the draft model. 26-2, most points, 14-0 against the median.",
     "checks": [lambda c: t(c, "2")["pre_rank"] - t(c, "2")["seed"] == 9]},
    {"team_id": "6", "title": "Darrius", "stat": "14th → 6th",
     "text": "Drafted last on the model, scored second-most, got in on points. Then projected as a favourite in his first playoff game since 2018.",
     "checks": [lambda c: t(c, "6")["pre_rank"] == 14, lambda c: qf(c, "6")["p_a"] < 50]},
    {"team_id": "4", "title": "Nathan", "stat": "13th → 5th",
     "text": "Twelfth in points, 16-12, in. The second-luckiest schedule in the league did a lot of the lifting.",
     "checks": [lambda c: t(c, "4")["pre_rank"] == 13 and rank_by(c, "points_for", "4") == 12]},
    {"team_id": "10", "title": "Chris", "stat": "First playoffs",
     "text": "33-78 all time coming into the season, never in the playoffs. Now 23-5 with a bye.",
     "checks": [lambda c: t(c, "10")["playoffs_before"] == 0]},
]

LOSERS = [
    {"team_id": "13", "title": "Jon", "stat": "1st → 14th",
     "text": "The best team on paper. 5-23, five straight losses to finish, and an 82% shot at the Sacco.",
     "checks": [lambda c: t(c, "13")["streak"] == "L5", lambda c: 81 <= t(c, "13")["p_sacco"] < 83]},
    {"team_id": "3", "title": "Will", "stat": "7th → 12th",
     "text": "Second-unluckiest team in the league, then the second-worst last month (104.0 a week). Sacco Bowl, Week 15.",
     "checks": [lambda c: rank_by(c, "luck", "3", reverse=False) == 2 and t(c, "3")["pre_rank"] == 7,
                lambda c: rank_by(c, "last4", "3", reverse=False) == 2 and near(t(c, "3")["last4"], 104.0, 0.05)]},
    {"team_id": "14", "title": "Greg (IR)", "stat": "9 wins benched",
     "text": "Best-lineup record 22-6. Actual record 13-15. Out by one win.",
     "checks": [lambda c: t(c, "14")["lineup_tax"] == 9]},
    {"team_id": "11", "title": "Greg (Miley)", "stat": "$0.14",
     "text": "Five straight wins and out anyway: even his perfect lineup missed the median by fourteen cents. $90 never spent.",
     "checks": [lambda c: t(c, "11")["seed"] == 7]},
    {"team_id": "7", "title": "Nishil", "stat": "3 titles, 9-19",
     "text": "Won it in 2017, 2022 and 2024. Plays Will in Week 15 to stay out of the Sacco final.",
     "checks": [lambda c: t(c, "7")["seed"] == 13]},
    {"team_id": "12", "title": "Abhishek", "stat": "Runner-up → 9th",
     "text": "Last year's runner-up. Swept 0-2 by 48.20 in Week 14 with the season on the line.",
     "checks": [lambda c: t(c, "12")["runner_ups"][-1] == 2025 and t(c, "12")["seed"] == 9]},
]


def blocks():
    return [("lede", [{"text": LEDE, "checks": LEDE_CHECKS}]),
            ("format", [{"text": "format", "checks": FORMAT_CHECKS}]),
            ("sacco", [{"text": SACCO, "checks": SACCO_CHECKS}]),
            ("favorites", FAVORITES), ("story", STORY), ("winners", WINNERS), ("losers", LOSERS)]
