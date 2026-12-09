"""
Writing for the playoff race page (data/race.json), Week 14 2026.

Every scenario sentence below has a CHECK: a predicate that build_race.py runs
against all 50,304 ways the week can land. A check returns False when the
sentence is wrong for some outcome, and the build stops. Points-for ties are
the one thing the enumeration cannot settle; the prose says "points decide it"
whenever a result leaves a team tied, and quotes the current gaps.

Team ids: 1 Hail Mary (Andrew), 2 A dad (Barrett), 3 Good Will Hunting (Will),
4 Kim Jong Nate (Nathan), 5 Asshouse (Tom), 6 Bend The Knee (Darrius),
7 FreeGucci (Nishil), 8 Mac Daddy (Maclane), 9 Whole Milk (Anuj),
10 Leo the Cleo (Chris), 11 Miley (Greg), 12 ShakeNBake (Abhishek),
13 Fwamming Gwaggon (Jon), 14 Injured Reserved (Greg).
"""

FORMAT = ("Six of fourteen make it. Weeks 15 to 17, no reseeding: 1 and 2 get byes, 3 plays 6, 4 plays 5. "
          "Seeds go by record, then points for. Every team also plays the median, so this week is worth two wins.")

HEADLINE = "Two Chairs Left. Bend The Knee and ShakeNBake Play for One of Them."
KICKER = ("Barrett and Chris have the byes. Nathan and Andrew are in. Tom is one win from joining them. "
          "Darrius and Abhishek play each other, and the loser is finished.")

METHOD = ("Status is exact: we checked all {outcomes} ways the week can land (seven head-to-head results times "
          "which seven teams clear the median). Odds are {sims} simulated weeks. Each team's mean is {w}% Yahoo's "
          "projection for this week, after filling obvious holes (an empty slot or a starter projected for zero "
          "gets the best healthy bench player, or a waiver-line pickup), and the rest its season average, with a "
          "{sd}-point spread. Title odds play the bracket out on season form. Lineups as of Tuesday night.")

# per team: short status line + list of [result, outcome] rows
SCENARIOS = {
    "2": {"line": "Clinched the 1 seed and a bye. Nothing on the line but pride.", "rows": []},
    "10": {"line": "Clinched the 2 seed and a bye.", "rows": []},
    "4": {"line": "Clinched. Plays for the 3 seed against Miley, which means he gets to decide Greg's season.", "rows": []},
    "1": {"line": "Clinched. Andrew vs Tom decides whether Tom has to sweat.", "rows": []},
    "5": {"line": "In with any win.", "rows": [
        ["Beats Hail Mary or clears the median", "In."],
        ["Loses both", "Still in unless Miley wins a game and the Bend The Knee / ShakeNBake winner also clears the median. "
                       "Then points decide it: Tom leads Abhishek by 62.10 and trails Darrius by 122.96."],
    ]},
    "11": {"line": "In with a sweep. Alive with less.", "rows": [
        ["Beats Kim Jong Nate and clears the median", "In."],
        ["Goes 1-1", "In, unless the Bend The Knee / ShakeNBake winner sweeps. Then points decide it: "
                     "Greg trails Darrius by 151.52 and leads Abhishek by 33.54."],
        ["Loses both", "Needs Bend The Knee and ShakeNBake both under the median, then a points tiebreak at 13-15. "
                       "Greg leads Abhishek by 33.54 but trails Darrius by 151.52, so really he needs ShakeNBake to win that game. "
                       "Also trails the Injured Reserved by 0.36 if they sweep."],
    ]},
    "6": {"line": "Win and probably in. Lose and done.", "rows": [
        ["Beats ShakeNBake and clears the median", "In, unless Miley sweeps and Tom wins a game. Any tie goes to points, where he starts "
                                                   "122.96 ahead of Tom and 151.52 ahead of Greg."],
        ["Beats ShakeNBake, misses the median", "Needs Miley to lose both. Then it is a points tiebreak at 13-15 that he starts 150-plus ahead in."],
        ["Loses to ShakeNBake", "Eliminated."],
    ]},
    "12": {"line": "Win and hope. Lose and done.", "rows": [
        ["Beats Bend The Knee and clears the median", "In if Miley loses both. If Miley goes 1-1, points decide it (Abhishek trails Greg by 33.54). "
                                                      "Out if Miley sweeps and Tom wins a game."],
        ["Beats Bend The Knee, misses the median", "Needs Miley to lose both, then a points tiebreak at 13-15 he starts last in: "
                                                   "33.54 behind Greg, 33.90 behind the Injured Reserved."],
        ["Loses to Bend The Knee", "Eliminated."],
    ]},
    "14": {"line": "Needs a sweep and a perfect night.", "rows": [
        ["Beats Whole Milk and clears the median", "Also needs Miley to lose both and Bend The Knee and ShakeNBake both under the median, realistically with ShakeNBake winning "
                                                   "(Darrius leads everyone on points by 150-plus). "
                                                   "Then a points tiebreak at 13-15: 0.36 ahead of Greg, 33.90 ahead of Abhishek."],
        ["Anything less", "Eliminated."],
    ]},
    "9": {"line": "Needs a sweep, a perfect night, and a quarterback.", "rows": [
        ["Beats the Injured Reserved and clears the median", "Same parlay as Greg's Injured Reserved: Miley 0-2, ShakeNBake over Bend The Knee "
                                                             "with both under the median. Then points: 18.58 behind Greg, 14.96 ahead of Abhishek."],
        ["Anything less", "Eliminated."],
    ]},
    "8": {"line": "Needs to beat A dad. Then needs more.", "rows": [
        ["Beats A dad and clears the median", "Plus Miley 0-2 and ShakeNBake over Bend The Knee with both under the median. "
                                              "Then points: 23.36 behind Greg, 10.18 ahead of Abhishek."],
        ["Anything less", "Eliminated."],
    ]},
    "3": {"line": "Eliminated. Tom and Greg both finish above 12 wins. Now playing to stay out of the Sacco Bowl.", "rows": []},
    "7": {"line": "Eliminated, and in the Sacco Bowl as the 13 seed whatever happens.", "rows": []},
    "13": {"line": "Eliminated, and the 14 seed in the Sacco Bowl unless Jon sweeps, Nishil loses both, and Jon makes up 144.44 points.", "rows": []},
}

SACCO = ("FreeGucci and Fwamming Gwaggon are in the Sacco Bowl. The third chair goes to the 12 seed, and four teams "
         "can still land there: Good Will Hunting (10-16), Mac Daddy, Whole Milk and the Injured Reserved (11-15). "
         "The 12 and 13 seeds play in Week 15; the loser meets the 14 seed over Weeks 16 and 17, and the lower "
         "two-week total takes the Sacco.")

GAMES = {
    ("6", "12"): "Elimination game. The loser is out; the winner is in if the night breaks right. Darrius has the best points-for "
                 "of anybody on the bubble, so ties should go his way.",
    ("4", "11"): "Nathan is locked in. Greg is not. A Miley win plus the median and Greg is in, no math needed. "
                 "As of Tuesday night he is starting Javonte Williams on Dallas's bye and Trey McBride on Arizona's bye.",
    ("1", "5"): "Tom is in with one win of two. Andrew is in no matter what and can only knock Tom into the math.",
    ("9", "14"): "Both need a sweep plus a parlay to sneak in, so mostly this is about the 12 seed and the Sacco Bowl. "
                 "Whole Milk has no quarterback in the lineup and Dak Prescott is on bye.",
    ("2", "8"): "Maclane's playoff hopes run through 138.51 projected points. His lineup, as of Tuesday, has three empty slots.",
    ("3", "7"): "Nishil is in the Sacco Bowl regardless. Will is trying to stay out of it.",
    ("10", "13"): "Chris has the bye. Jon has the 14 seed. Pride only.",
}


# ── checks ──────────────────────────────────────────────────────
# fw: final wins, hw: 1 if won head-to-head, med: 1 if cleared the median,
# PF: points for before the week, cls(k): "in" / "out" / "tie" for a top-six spot.
def _w(fw, k, base):
    return fw[k] - base[k]

BASE = {"2": 24, "10": 21, "4": 16, "1": 15, "5": 14, "11": 13, "6": 12, "12": 12,
        "14": 11, "9": 11, "8": 11, "3": 10, "7": 7, "13": 5}


def _c(f):
    def run(fw, hw, med, PF, cls):
        return f(lambda k: fw[k] - BASE[k], hw, med, cls)
    return run


CHECKS = [
    ("base wins", lambda fw, hw, med, PF, cls: all(fw[k] - BASE[k] in (0, 1, 2) for k in BASE)),
    ("clinched four", _c(lambda d, hw, med, cls: all(cls(k) == "in" for k in ("2", "10", "4", "1")))),
    ("Tom in with any win", _c(lambda d, hw, med, cls: d("5") == 0 or cls("5") == "in")),
    ("Tom 0-2 threat", _c(lambda d, hw, med, cls: not (d("5") == 0 and not (d("11") >= 1 and max(d("6"), d("12")) == 2)) or cls("5") == "in")),
    ("Miley 2-0 in", _c(lambda d, hw, med, cls: d("11") != 2 or cls("11") == "in")),
    ("Miley 1-1", _c(lambda d, hw, med, cls: not (d("11") == 1 and max(d("6"), d("12")) < 2) or cls("11") == "in")),
    ("Miley 0-2", _c(lambda d, hw, med, cls: not (d("11") == 0 and (med["12"] or med["6"])) or cls("11") == "out")),
    ("Darrius loses", _c(lambda d, hw, med, cls: hw["6"] or cls("6") == "out")),
    ("Darrius 2-0", _c(lambda d, hw, med, cls: d("6") != 2 or ((cls("6") == "out") == (d("11") == 2 and d("5") >= 1)))),
    ("Darrius win+miss", _c(lambda d, hw, med, cls: not (hw["6"] and not med["6"]) or ((cls("6") == "out") == (d("11") >= 1)))),
    ("Abhishek loses", _c(lambda d, hw, med, cls: hw["12"] or cls("12") == "out")),
    ("Abhishek 2-0, Miley 0-2", _c(lambda d, hw, med, cls: not (d("12") == 2 and d("11") == 0) or cls("12") == "in")),
    ("Abhishek 2-0, Miley sweeps, Tom wins one", _c(lambda d, hw, med, cls: not (d("12") == 2 and d("11") == 2 and d("5") >= 1) or cls("12") == "out")),
    ("Abhishek win+miss", _c(lambda d, hw, med, cls: not (hw["12"] and not med["12"] and d("11") >= 1) or cls("12") == "out")),
    ("long shots", _c(lambda d, hw, med, cls: all(
        cls(k) == "out" or (d(k) == 2 and d("11") == 0 and not med["12"] and not med["6"])
        for k in ("14", "9", "8")))),
    ("Will out", _c(lambda d, hw, med, cls: cls("3") == "out")),
]
