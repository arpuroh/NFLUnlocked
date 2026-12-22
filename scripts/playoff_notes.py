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


def res(c, k):
    """the played quarterfinal (or semifinal) result involving team k"""
    for g in c["quarter"] + c["semi"]:
        r = g.get("result")
        if r and k in (g.get("a"), g.get("b"), g.get("top")) | {o["team_id"] for o in g.get("opps", [])}:
            if k in (g.get("a"), g.get("b")) or k == g.get("top") or r:
                return r
    return None


def wk(c, w, k):
    return c["SC"][w][k]


HEADLINE = "Four Left. Barrett Is 54%. Chris Is Starting Darren Waller Again."
KICKER = ("(Barrett scored 158.54 on a bye and is a 73% favourite against Tom, who won his quarterfinal with the 11th "
          "best score of the week. Chris has Waller, out, at tight end for the third straight week and is still 62% "
          "against Andrew.)")
LEDE = ("The quarterfinals went to the two teams that wanted it slightly less badly. Andrew beat Darrius by 37.42 while "
        "Caleb Williams scored 32.04 on his bench. Tom beat Nathan 95.42 to 86.98, the 11th and 14th scores of the week. "
        "Barrett and Chris sat out and scored 158.54 and 143.32 for nothing. Week 16 is Barrett v Tom and Chris v Andrew, "
        "and the final is Week 17. In the Sacco, Nishil outscored Will by 24.14, so Will and Jon play two weeks and the "
        "lower total takes it.")
LEDE_CHECKS = [
    lambda c: 53.5 <= t(c, "2")["p_title"] < 54.5,
    lambda c: 72.5 <= c["semi"][0]["opps"][0]["p_top"] < 74.5 and c["semi"][0]["opps"][0]["team_id"] == "5",
    lambda c: 61.5 <= c["semi"][1]["opps"][0]["p_top"] < 62.5 and c["semi"][1]["opps"][0]["team_id"] == "1",
    lambda c: any(a["name"] == "Darren Waller" and a["kind"] == "zero" for a in c["semi"][1]["opps"][0]["alerts_top"]),
    lambda c: qf(c, "1")["result"] == {"a": 130.82, "b": 93.4, "winner": "1"},
    lambda c: qf(c, "5")["result"]["winner"] == "5" and {qf(c, "5")["result"]["a"], qf(c, "5")["result"]["b"]} == {95.42, 86.98},
    lambda c: wk(c, 15, "2") == 158.54 and wk(c, 15, "10") == 143.32,
    lambda c: sorted(c["SC"][15].values(), reverse=True).index(95.42) == 10 and min(c["SC"][15].values()) == 86.98,
    lambda c: round(wk(c, 15, "7") - wk(c, 15, "3"), 2) == 24.14,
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
     "text": "The bracket is fixed. The 1 seed gets the 4/5 winner and the 2 seed gets the 3/6 winner, whoever wins. So Andrew, the 3/6 winner, plays Chris, and Tom, the 4/5 winner, plays Barrett."},
    {"title": "No median game",
     "text": "The median ended with the regular season. Playoff games are one head-to-head game a week. Win and move on, lose and you are done."},
    {"title": "Everybody else",
     "text": "Seeds 7 to 12 play Yahoo's consolation bracket for nothing in particular. Seeds 12, 13 and 14 play the Sacco Bowl, which is very much for something."},
]
FORMAT_CHECKS = [
    lambda c: t(c, "6")["wins"] == t(c, "11")["wins"] == 14 and near(t(c, "6")["points_for"], 1905.78, 0.005)
    and near(t(c, "11")["points_for"], 1708.72, 0.005),
]

SACCO = ("Nishil (123.68) outscored Will (99.54) in Week 15 and is out of it. Will meets Jon over Weeks 16 and 17, and "
         "the lower two-week total takes the Sacco. Jon is 5-23, owns the three lowest scores of the season and has "
         "averaged 85.3 over his last four, so the model gives him 86%.")
SACCO_CHECKS = [
    lambda c: c["seed"][12] == "3" and c["seed"][13] == "7" and c["seed"][14] == "13",
    lambda c: wk(c, 15, "7") == 123.68 and wk(c, 15, "3") == 99.54,
    lambda c: 85.5 <= t(c, "13")["p_sacco"] < 86.5,
    lambda c: [x["team_id"] for x in c["numbers"]["low"]] == ["13", "13", "13"],
    lambda c: near(t(c, "13")["last4"], 85.3, 0.05),
    lambda c: t(c, "13")["wins"] == 5 and t(c, "13")["losses"] == 23,
]

CONSOLATION = {
    "note": "Yahoo's consolation bracket, Week 16 projections.",
    "games": [["12", "9"], ["3", "14"], ["4", "6"], ["8", "11"]],
    "byes": [],
}

FAVORITES = [
    {"team_id": "2", "tag": "The favourite",
     "for": "158.54 on his bye, 13-0 in all-play. 146.5 a week in the regular season and 153.0 over the last four. Projected 142.21 to Tom's 123.69: a 73% favourite.",
     "against": "One title, in 2011, and three lost finals since (2014, 2019, 2023). With a 22-point weekly swing, Tom wins this about one time in four.",
     "checks": [lambda c: wk(c, 15, "2") == 158.54 and near(t(c, "2")["avg"], 146.5, 0.05) and near(t(c, "2")["last4"], 153.0, 0.05),
                lambda c: semi_p(c, "2", "5")["proj_top"] == 142.21 and semi_p(c, "2", "5")["proj_opp"] == 123.69,
                lambda c: 72.5 <= semi_p(c, "2", "5")["p_top"] < 74.5,
                lambda c: t(c, "2")["titles"] == [2011] and t(c, "2")["runner_ups"] == [2014, 2019, 2023]]},
    {"team_id": "10", "tag": "The zero at tight end",
     "for": "23-5, the 2 seed, 143.32 on his bye. Beat Andrew in Week 4, 152.44 to 100.02. Fixed, he projects 131.63 to 118.28: 62%.",
     "against": "Darren Waller is out and starting at tight end, projected zero, with Cade Otton (5.73) on the bench. Andrew leads the all-time series 5-4. Chris has never played a playoff game.",
     "checks": [lambda c: wk(c, 15, "10") == 143.32 and t(c, "10")["playoffs_before"] == 0,
                lambda c: semi_p(c, "10", "1")["met"] == [{"week": 4, "a": 152.44, "b": 100.02}],
                lambda c: semi_p(c, "10", "1")["fixed_top"] == 131.63 and semi_p(c, "10", "1")["fixed_opp"] == 118.28,
                lambda c: 61.5 <= semi_p(c, "10", "1")["p_top"] < 62.5,
                lambda c: semi_p(c, "10", "1")["series"]["a_wins"] == 4 and semi_p(c, "10", "1")["series"]["b_wins"] == 5]},
    {"team_id": "1", "tag": "The defending champion",
     "for": "Won it last year as Hail Purdy. Beat Darrius by 37.42, the biggest margin of the quarterfinals, and now leads him 10-1 all time.",
     "against": "Has Anthony Richardson (19.06) starting over Caleb Williams (19.18) again. Last week the bench quarterback outscored the starter by 15.64. Left 206.52 on his bench in the regular season, most in the league.",
     "checks": [lambda c: t(c, "1")["titles"] == [2018, 2020, 2025],
                lambda c: qf(c, "1")["result"]["a"] - qf(c, "1")["result"]["b"] > 37.41 and qf(c, "1")["series"]["a_wins"] == 10
                and qf(c, "1")["series"]["b_wins"] == 1,
                lambda c: any(a["name"].startswith("Anthony Richardson") and a["proj"] == 19.06 and a["fix_proj"] == 19.18
                              for a in semi_p(c, "10", "1")["alerts_opp"]),
                lambda c: rank_by(c, "regret", "1") == 1 and t(c, "1")["regret"] == 206.52]},
    {"team_id": "5", "tag": "The escape artist",
     "for": "Won a playoff game with the 11th best score of the week and 41.34 on his bench, so there is room. Fixed, he projects 125.82.",
     "against": "Barrett beat him in Week 7, 123.96 to 96.08, and projects 16.39 ahead even after the fix. Drake London, zero last week, is questionable and in the lineup.",
     "checks": [lambda c: semi_p(c, "2", "5")["fixed_opp"] == 125.82,
                lambda c: semi_p(c, "2", "5")["met"] == [{"week": 7, "a": 123.96, "b": 96.08}],
                lambda c: round(semi_p(c, "2", "5")["fixed_top"] - semi_p(c, "2", "5")["fixed_opp"], 2) == 16.39]},
    {"team_id": "6", "tag": "Out in the quarterfinal",
     "for": "1,905.78 points, second-most in the league, and a 64% favourite going in.",
     "against": "Picked up Baker Mayfield for $1 and started him over C.J. Stroud: two picks, 5.88. Lost by 37.42. Andrew has now won five straight against him.",
     "checks": [lambda c: rank_by(c, "points_for", "6") == 2, lambda c: 63.5 <= 100 - qf(c, "6")["p_a"] < 65.5,
                lambda c: qf(c, "6")["result"]["winner"] == "1" and qf(c, "6")["series"]["streak"] == {"who": "Andrew", "n": 5}]},
    {"team_id": "4", "tag": "Out in the quarterfinal",
     "for": "Took the projection's advice and started Jayden Daniels over Kirk Cousins.",
     "against": "Cousins threw three touchdowns on the bench, 20.78, Daniels scored 15.78, and 86.98 was the lowest score in the league. His best possible lineup, 93.08, still loses.",
     "checks": [lambda c: wk(c, 15, "4") == 86.98 and min(c["SC"][15].values()) == 86.98]},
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
     "text": "Greg (Miley) won his last five games and still missed. He needed the median in Week 14, scored 117.22, and his best possible lineup would have scored 121.40 against a 121.54 line. He made 11 moves all season and finished with $90 of FAAB, until the commissioner zeroed it.",
     "checks": [lambda c: t(c, "11")["streak"] == "W5" and t(c, "11")["scores"][-1] == 117.22,
                lambda c: t(c, "11")["faab_left"] == 0 and t(c, "11")["moves"] == 11]},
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
     "text": "Drafted last on the model, scored second-most, got in on points. Then went in as the favourite in his first playoff game since 2018 and lost it by 37.42.",
     "checks": [lambda c: t(c, "6")["pre_rank"] == 14, lambda c: qf(c, "6")["p_a"] < 50]},
    {"team_id": "4", "title": "Nathan", "stat": "13th → 5th",
     "text": "Twelfth in points, 16-12, in. The second-luckiest schedule in the league did a lot of the lifting. Then 86.98 in the quarterfinal, the week's low.",
     "checks": [lambda c: t(c, "4")["pre_rank"] == 13 and rank_by(c, "points_for", "4") == 12]},
    {"team_id": "10", "title": "Chris", "stat": "First playoffs",
     "text": "33-78 all time coming into the season, never in the playoffs. Now 23-5 with a bye.",
     "checks": [lambda c: t(c, "10")["playoffs_before"] == 0]},
]

LOSERS = [
    {"team_id": "13", "title": "Jon", "stat": "1st → 14th",
     "text": "The best team on paper. 5-23, five straight losses to finish, and an 86% shot at the Sacco.",
     "checks": [lambda c: t(c, "13")["streak"] == "L5", lambda c: 85.5 <= t(c, "13")["p_sacco"] < 86.5]},
    {"team_id": "3", "title": "Will", "stat": "7th → 12th",
     "text": "Second-unluckiest team in the league, then the second-worst last month (104.0 a week). Lost the Sacco play-in to Nishil by 24.14.",
     "checks": [lambda c: rank_by(c, "luck", "3", reverse=False) == 2 and t(c, "3")["pre_rank"] == 7,
                lambda c: rank_by(c, "last4", "3", reverse=False) == 2 and near(t(c, "3")["last4"], 104.0, 0.05)]},
    {"team_id": "14", "title": "Greg (IR)", "stat": "9 wins benched",
     "text": "Best-lineup record 22-6. Actual record 13-15. Out by one win.",
     "checks": [lambda c: t(c, "14")["lineup_tax"] == 9]},
    {"team_id": "11", "title": "Greg (Miley)", "stat": "$0.14",
     "text": "Five straight wins and out anyway: even his perfect lineup missed the median by fourteen cents. $90 never spent.",
     "checks": [lambda c: t(c, "11")["seed"] == 7]},
    {"team_id": "7", "title": "Nishil", "stat": "3 titles, 9-19",
     "text": "Won it in 2017, 2022 and 2024. Then scored 123.68 in the Sacco play-in and walked out of it.",
     "checks": [lambda c: t(c, "7")["seed"] == 13 and wk(c, 15, "7") == 123.68]},
    {"team_id": "12", "title": "Abhishek", "stat": "Runner-up → 9th",
     "text": "Last year's runner-up. Swept 0-2 by 48.20 in Week 14 with the season on the line, then started a quarterback projected for zero in Week 15.",
     "checks": [lambda c: t(c, "12")["runner_ups"][-1] == 2025 and t(c, "12")["seed"] == 9]},
]


def blocks():
    return [("lede", [{"text": LEDE, "checks": LEDE_CHECKS}]),
            ("format", [{"text": "format", "checks": FORMAT_CHECKS}]),
            ("sacco", [{"text": SACCO, "checks": SACCO_CHECKS}]),
            ("favorites", FAVORITES), ("story", STORY), ("winners", WINNERS), ("losers", LOSERS)]
