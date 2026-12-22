# -*- coding: utf-8 -*-
"""
Every line of prose for the weekly recap. build_week.py does the arithmetic and
imports NOTES; keeping the writing here means a re-scrape never overwrites a joke.

House rule, same as everywhere else on this site: full savage, fantasy decisions
only. Lineups, drafts, waivers, money. Never anybody's real life.

Remember the league plays TWO games a week - the matchup and the league median - so
a weekly record is 2-0, 1-1 or 0-2. Never write "won this week" about a 1-1.

Game notes are keyed by the WINNING team_id:
  1 Hail Mary · 2 A dad · 3 Good Will Hunting · 4 Kim Jong Nate
  5 The Asshouse Always Wins · 6 Bend The Knee · 7 FreeGucci · 8 Mac Daddy
  9 Talk Darty to Me · 10 Leo the Cleo · 11 Miley · 12 ShakeNBake
  13 Fwamming Gwaggon · 14 The Injured Reserved
"""

WEEK1 = {
    "headline": "Fourteen Managers Walked In. Nine Of Them Left Evidence.",
    "kicker": "(week 1, and the benches scored 247 points)",
    "lede": (
        "The model said this league would average 106 points a week. Week 1 came in at "
        "126 and change, which means every single one of you is about to mistake variance "
        "for genius. Two teams cleared 155. One team started a quarterback who threw for "
        "13 yards. Three managers lost a game they had the points to win, sitting on their "
        "own bench, in street clothes, watching. Then the median came for the rest: 117.91, "
        "the second opponent nobody gets to game-plan for. It saved two managers who lost "
        "their matchup and it took a win away from two who won theirs. Five of you are 2-0. "
        "Five of you are 0-2. Nothing you learned this week is real, and all of it is permanent."
    ),

    # one line under each game on the scoreboard
    "games": {
        14: "The two lowest scores of the week found each other, like they were "
            "supposed to. Greg made seven roster moves this week, more than anybody, "
            "and used exactly none of them to notice that Kyle Monangai was about to "
            "go for 20.4 on his bench while Jaylen Waddle caught one pass for two "
            "yards in his starting lineup. He won the matchup and then lost to the "
            "median by 12.37, so the reward for all that activity is 1-1. Anuj drew "
            "the only opponent in the league he could have beaten and still went 0-2.",
        4: "The cleanest win of the week and the dirtiest loss. Nathan is the only "
           "manager in this league who started his best available eleven, full stop, "
           "100 percent of the points he had, and it bought him a 2-0 by exactly 0.53 "
           "points over the median. Greg, the other Greg, started a quarterback for 5.1, "
           "a kicker for 1.0 and a wide receiver in the IDP slot for 2.6. That is 8.7 "
           "points from three roster spots. He lost by 8.68 and went 0-2. "
           "Do the math, it's already done.",
        1: "309 combined points, the best game on the board, and both managers "
           "should feel terrible. Andrew won it 162 to 147 with Caleb Williams and "
           "37.26 points glued to his bench and Kyle Pitts posting a clean zero in "
           "his starting lineup. Tom had the single best roster in the league on "
           "Sunday, 179.18 points of it, and played 147.28. Mahomes and Goedert "
           "watched from the couch. That is the whole game, right there. The only mercy "
           "is that 147.28 cleared the median by 29.37, so Tom banked the half he did "
           "not have to think about and goes to 1-1.",
        7: "Nishil scored 116.80, which is 10 points below league average, and won "
           "by 23. That is what happens when the man across from you pays $63 for a "
           "receiver who catches two balls for 12 yards. Will's starting lineup "
           "featured $84 of wideout producing 4.6 points while a $1 rookie put up "
           "12.9 on his bench. Zero all-play wins, and 0-2. But hold the parade in "
           "Gucci: 116.80 missed the median by 1.11, so winning by 22.70 bought Nishil "
           "a 1-1 anyway. One more catch anywhere on that roster and he is 2-0.",
        12: "Abhishek left 2.18 points on the bench, the best lineup management in "
            "the league that did not go clean, and it did not matter, because "
            "Darrius started Sam Darnold. Thirteen passing yards. 0.52 points. "
            "C.J. Stroud, also one dollar, also on the roster, threw for 274 and "
            "two scores from the bench. The $1 quarterback lottery has a losing "
            "ticket and Bend The Knee bought it. Darrius still cleared the median by "
            "7.67, which is the fantasy equivalent of getting hit by a bus and keeping "
            "your wallet. 1-1.",
        10: "The preseason number one against the preseason number two, and it was "
            "over by the second quarter. Chris got 35.66 from Josh Allen and 33.1 "
            "from Gibbs and never looked back. Jon started a $22 tight end who did "
            "not play a snap, a quarterback who scored 6.44, and benched the guy "
            "who threw for 387. 110 points a week was the projection. This is the "
            "kind of week that makes a projection feel personal.",
        2: "The biggest beating of the week, 52.58, delivered by a man whose "
           "quarterback finished with 0.62 points. Barrett started Kyler Murray, "
           "watched him throw for 18 yards and an interception, and still put up "
           "157.06 because Kenneth Walker went for 34.6 and Chuba Hubbard went for "
           "22.2. Maclane got 24.96 from Lamar Jackson and then the rest of his "
           "roster filed for unemployment, 13 points under the median, 0-2.",
    },

    # section intros
    "sections": {
        "awards": "Ten citations from a single Sunday. Every one of them is a number "
                  "somebody chose on purpose.",
        "games": "Now the long version, closest game first. Scores, lineups, and what "
                 "each manager did to himself.",
        "median": "This league plays two games a week: your matchup, and the league "
                  "median. Week 1's line was 117.91. Seven teams cleared it and seven did "
                  "not, which is what a median is, and it is the one opponent that does not "
                  "care who you were scheduled against. Bars run from the line. Right is a win.",
        "standings": "Week 1 scoring, all-play record, and how much of your own "
                     "roster you actually managed to start, plus both results. Efficiency is what you "
                     "scored over what your best legal lineup would have scored. "
                     "Injured reserve does not count against you. Everything else does.",
        "bench": "247.36 points sat on benches this week. That is nearly two full "
                 "winning scores, in street clothes, doing nothing. Here is where "
                 "they were sitting.",
        "money": "Every dollar from draft night, priced against exactly one Sunday "
                 "of work. It is a sample of one and it is completely unfair, which "
                 "is the entire point of running it.",
        "draftvs": "Preseason projections against what actually happened. The model "
                   "ranked all fourteen of you in September on projected points per "
                   "week. One week is noise. Enjoy the noise.",
        "studs": "The best and worst individual performances of Week 1, measured "
                 "against what Yahoo thought they would do.",
        "waivers": "FAAB and roster moves through the end of Week 1. Waivers run "
                   "Tuesday night, so this board is a snapshot, not a shopping list. "
                   "Nobody here is telling you who to pick up. Half of you would do "
                   "the opposite out of spite anyway.",
    },

    # award, winner team name, and the receipt
    "awards": [
        {"title": "The $34 Per Point Award",
         "winner": "The Injured Reserved",
         "line": "Jaylen Waddle, $24, one reception, two yards, 0.70 points. "
                 "That is $34.29 per fantasy point. He won the game anyway, which "
                 "somehow makes it worse."},
        {"title": "Bench Warrant Issued",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "36.84 points left on the bench, the most in the league, in a game "
                 "lost by 8.68. Jalen Coker cost two dollars and scored 30.8 from the "
                 "sideline. Jared Goff threw for two touchdowns next to him."},
        {"title": "The Perfect Lineup, Entirely Wasted",
         "winner": "Kim Jong Nate",
         "line": "The only 100 percent efficiency in the league. Started his best "
                 "eleven, every slot, no regrets. Finished seventh in scoring. "
                 "Sometimes the best you have is 118.44."},
        {"title": "Least Necessary Flex",
         "winner": "A dad",
         "line": "Won by 52.58 points while his starting quarterback threw for "
                 "18 yards and an interception. Kyler Murray scored 0.62. "
                 "The other ten starters scored 156.44."},
        {"title": "The Ja'Marr Chase Memorial Receipt",
         "winner": "Good Will Hunting",
         "line": "$63 for two catches and 12 yards. Add $21 of Terry McLaurin for "
                 "14 more. That is $84 of wide receiver, 26 yards, 4.6 points, and "
                 "the lowest score in the league."},
        {"title": "Thirteen Yards",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Sam Darnold: 13 passing yards, 0.52 fantasy points, started at "
                 "quarterback on purpose, in a league where C.J. Stroud was on the "
                 "same bench for the same one dollar."},
        {"title": "Rebrand Of The Year",
         "winner": "Talk Darty to Me 🎯",
         "line": "Changed the name from Poop Squad after the draft, then went 1-13 "
                 "in all-play and scored 98.10. Jordan Addison and Davante Adams "
                 "combined for 4.1 points out of the starting lineup. New name, "
                 "same squad."},
        {"title": "Won The Game, Lost The Week",
         "winner": "FreeGucci",
         "line": "Beat Good Will Hunting by 22.70 and missed the median by 1.11. "
                 "A single catch anywhere on the roster is the difference between 2-0 "
                 "and 1-1, and he will think about that until November."},
        {"title": "Half A Point From A Different Season",
         "winner": "Fwamming Gwaggon",
         "line": "117.38 against a median of 117.91. As the 8th-highest score in a "
                 "14-team league he helped set that number, then lost to it by 0.53 "
                 "and left Week 1 at 0-2 as the preseason favourite."},
        {"title": "Paid In Full",
         "winner": "ShakeNBake",
         "line": "Isaiah Likely, three dollars, 23.80 points, the best tight end "
                 "week in the league. Trevor Lawrence, seven dollars, four "
                 "touchdowns. 98.6 percent lineup efficiency. Annoying."},
    ],

    "waiver_note": (
        "Waivers process Tuesday night. This page refreshes Wednesday with what "
        "cleared, what it cost, and which of you spent real FAAB money on a Week 1 "
        "box score. No recommendations here, ever. Figure out your own roster."
    ),
}


WEEK2 = {
    "headline": "Last Week's Geniuses Have Asked Us Not To Bring It Up",
    "kicker": "(week 2, and we are bringing it up)",
    "lede": (
        "Last week this league averaged 126 points and fourteen people decided they were good "
        "at this. This week it averaged 114.81 and the invoice arrived. Hail Mary went from "
        "162.10 to 97.72. ShakeNBake went from 155.60 to 72.04, the lowest score in the league, "
        "days after spending $70 of FAAB. Good Will Hunting went from last place to 2-0. "
        "Bend The Knee, ranked 14th of 14 in the preseason, played a perfect lineup, scored "
        "168.86 and beat the preseason favourite by more than the preseason favourite scored. "
        "Three teams are 4-0. Three teams are 0-4, and one of them is Greg (Miley), whose best "
        "possible lineup would be 4-0. We checked. Twice."
    ),

    "games": {
        5: "Tom finally started Patrick Mahomes, who threw for 382 and three touchdowns, and "
           "finally started Dallas Goedert, who caught one ball for four yards. Last week "
           "Goedert scored 21.7 on the bench. Fantasy football is the only sport where you are "
           "punished for learning. Anuj lost this by 6.52 with Tre Tucker's 21.4 on the bench "
           "and the most on-brand disaster in league history: a team named Talk Darty to Me got "
           "20 passing yards and 0.80 points out of Jaxson Dart. Davante Adams went for 38.5, "
           "which was very kind of him and changed nothing. 0-4.",
        10: "Chris got 40.82 from Josh Allen and is 4-0 despite starting two receivers who "
            "combined for 1.5 points. Maclane's lineup did everything in its power to lose: $18 "
            "of fresh FAAB on Mike Gesicki, started at tight end, zero points, with George "
            "Kittle's 16.0 on the bench next to a Vikings defense that scored 17.06 while the "
            "Chiefs defense he picked up off the street scored 6.5. His best lineup scores "
            "147.98 and wins this game by 11.88. His kicker, Cameron Dicker, has now scored "
            "exactly 2.00 points in back-to-back weeks. The median bailed him out by 0.90 for a "
            "1-1 he did nothing to earn.",
        2: "Barrett is 4-0 with a quarterback room that has produced 6.94 points in two weeks. "
           "Kyler Murray gave him 0.62, so he picked Carson Wentz up off the street, and Wentz "
           "gave him 6.32. Amon-Ra St. Brown went for 31.7 and it turns out this roster does "
           "not need a quarterback, and neither does Barrett. Greg (Miley) lost this by 19.78 "
           "while his bench scored 100.72: Jared Goff 29.78, Bryce Young 24.08 (bought for $10 "
           "on Tuesday, benched on Sunday), Dalton Schultz 21.0 on twelve catches, Jonah Coleman "
           "13.3, Jalen Coker 12.56. His best lineup wins this game. It also would have won last "
           "week's. More on that below, if you can stand it.",
        14: "Greg (IR) is on 15 roster moves in two weeks, more than the six quietest managers "
            "in this league combined, and that includes adding Nate Landman on September 10 "
            "and then adding Nate Landman again on September 20. He won the matchup for the "
            "second week running and lost to the median for the second week running, by 4.16 "
            "this time, so he is 2-0 against his schedule and 0-2 against the league. Nishil got "
            "negative points from DJ Moore: minus one rushing yard, zero catches, minus 0.10. "
            "That is not a bad week. That is a fine for showing up.",
        4: "Nathan played his second perfect lineup in two weeks, has made one roster move all "
           "season, and is 4-0 on scores of 118.44 and 126.46, which is the least exciting way "
           "to be undefeated and he could not care less. CeeDee Lamb went for 33.3 and Brandon "
           "Aubrey kicked 129 yards of field goals. Andrew went from the league's high score to "
           "97.72 by doing exactly what he did last week: benching the right quarterback. Last "
           "week it was Caleb Williams and 37.26. This week it was Dak Prescott, four "
           "touchdowns, 29.76, while Jalen Hurts started and threw two picks.",
        3: "Will's first win of the season, and it came against the man who built this website. "
           "Ja'Marr Chase, the $63 receiver who caught two balls for 12 yards in Week 1, went "
           "for 23.0, and Will's $35 waiver pickup Romeo Doubs added 11.1. Will also benched "
           "Denzel Boston again, and Boston scored 18.0 on the bench again, which puts the $1 "
           "rookie at 30.9 points in two weeks from a bench Will refuses to look at. Abhishek "
           "scored 72.04, the lowest score in the league, zero all-play wins, on a roster he "
           "spent $70 of FAAB rebuilding this week. His lineup was 95.1 percent efficient. "
           "The lineup was fine. The roster is the problem, and the roster is what he paid for.",
        6: "Darrius started Sam Darnold last week for 0.52 points. This week Darnold is on "
           "injured reserve, which is the most useful thing he has done for this roster, and "
           "Darrius put up 168.86, the high score of the week by 32.76, with a perfect lineup. "
           "Jaxon Smith-Njigba 40.0 on three touchdowns, Travis Kelce 21.6, James Cook 21.4, "
           "Stefon Diggs 19.2. The preseason model ranked this team 14th of 14. Jon's team, "
           "which the same model ranked 1st, scored 82.22. The winning margin, 86.64, was bigger "
           "than the losing score. The preseason favourite is 0-4 and his $22 tight end has "
           "0.80 points on the season.",
    },

    "sections": {
        "awards": "Ten citations. Every one of them is a decision somebody made on purpose, on "
                  "a phone, in public.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench.",
        "median": "Week 2's line was 118.02. The two teams either side of it, 7th and 8th, made "
                  "or missed it by 0.90 each, which is becoming a tradition. Right of the line "
                  "is a win.",
        "standings": "Week 2 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you.",
        "bench": "194.22 points sat on benches this week, down from 247 last week, which is the "
                 "closest thing to personal growth this league has shown.",
        "faab": "Tuesday's waivers and the week's free agents, audited: every dollar, what it "
                "bought, and what that player did the same Sunday. This is a receipt, not a "
                "shopping list. Nobody here is telling you who to pick up.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. Two weeks is still unfair. It is less unfair than one.",
        "studs": "The best and worst individual starts of Week 2, measured against what Yahoo "
                 "thought they would do.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        10: "Josh Allen has 76.48 points in two weeks and Chris started two receivers who "
            "combined for 1.5 this week. Number one anyway. The system works when your "
            "quarterback is a cheat code.",
        2: "Undefeated with 6.94 points of quarterback play across two weeks. Barrett has "
           "invented football without the forward pass and nobody has the heart to tell him.",
        6: "Ranked 14th in the preseason. Now 3rd, with the biggest score of the year and a "
           "perfect lineup. Getting Sam Darnold off the field is the best personnel decision "
           "anyone has made this season.",
        4: "Two perfect lineups, one roster move, zero excitement, 4-0. Nathan plays fantasy "
           "football the way accountants play poker, and he is taking everybody's money.",
        5: "Best-lineup record 4-0, real record 3-1, and the missing win is Mahomes and Goedert "
           "on the Week 1 bench. Tom has since learned to start them. Goedert has since "
           "learned to stop scoring.",
        1: "From 162 to 97. Three quarterbacks, two weeks, and the wrong one started both times. "
           "Andrew is the commissioner, so complaints about this blurb can go to Andrew.",
        3: "Up seven, the biggest climb of the week, because Ja'Marr Chase remembered what he "
           "is paid for. Denzel Boston has 30.9 points and zero starts. Will is saving him for "
           "something.",
        14: "Fifteen moves. Added Nate Landman twice. Undefeated against his opponents, winless "
            "against the median, and the best-lineup version of this team is 4-0. Greg is very "
            "busy doing something.",
        12: "Spent 70 percent of the season's FAAB this week and scored 72.04 on Sunday. The "
            "two biggest bids, $52 between them, sat on the bench for 7.5 points. Saquon Barkley "
            "also cost $52 and scored 2.5. The man who runs this website would like everyone to "
            "stop visiting it.",
        8: "Up two spots on the strength of the median and nothing else. Paid $18 for a tight "
           "end who scored zero while George Kittle sat. The kicker has scored exactly 2.00 in "
           "each of the last two weeks, which at least suggests a process.",
        11: "The best lineup on this roster is 4-0. The lineup Greg started is 0-4. His bench "
            "scored 100.72 on Sunday. The other Greg in this league made fifteen moves; this "
            "one could stand to make a single correct one.",
        7: "DJ Moore scored negative points. Not a low number, a negative one. George Pickens "
           "has 11.3 on the season at $37. The only win so far came against Week 1's lowest score.",
        9: "Named the team after Jaxson Dart, then Jaxson Dart threw for 20 yards. Tre Tucker's "
           "21.4 on the bench would have won both games this week. The rebrand is 0-4 and has "
           "asked for its old name back.",
        13: "Preseason number one. Now 0-4, 14th, 7-19 in all-play, and outscored by 86.64 in a "
            "single game. The model that ranked this team first has been taken out back.",
    },

    "awards": [
        {"title": "The Undefeated Ghost",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Greg's best possible lineup is 4-0. The lineup Greg actually started is 0-4. "
                 "His bench scored 100.72 on Sunday, including 24.08 from Bryce Young, whom he "
                 "bought for $10 on Tuesday specifically not to play."},
        {"title": "Named After His Quarterback, Unfortunately",
         "winner": "Talk Darty to Me 🎯",
         "line": "Jaxson Dart: 20 passing yards, 0.80 points, started by a team called Talk "
                 "Darty to Me. Baker Mayfield sat on the bench with 13.18. The branding held. "
                 "The quarterback did not."},
        {"title": "The $70 Week",
         "winner": "ShakeNBake",
         "line": "$70 of a $100 season budget in a single week, for 22.2 points. $52 of it went "
                 "to two bench players who scored 7.5, the same $52 he paid for Saquon Barkley, "
                 "who scored 2.5. He also paid $13 to re-sign Kayshon Boutte, a receiver he had "
                 "picked up for free the week before."},
        {"title": "Any Quarterback But That One",
         "winner": "Hail Mary",
         "line": "Week 1: benched Caleb Williams, who outscored the starter by 12.54. Week 2: "
                 "benched Dak Prescott, four touchdowns, who outscored the starter by 11.60. "
                 "Three quarterbacks on the roster and a perfect record of starting the wrong one."},
        {"title": "Finally Started Him",
         "winner": "The Asshouse Always Wins",
         "line": "Dallas Goedert, Week 1, on the bench: 21.7 points. Dallas Goedert, Week 2, in "
                 "the starting lineup: one catch, four yards, 0.90. Tom will never trust anything "
                 "again and he is right not to."},
        {"title": "$18 For A Zero",
         "winner": "Mac Daddy",
         "line": "Mike Gesicki, bought Tuesday, started Sunday at tight end, zero points. George "
                 "Kittle on the bench: 16.0. The Vikings defense on the bench: 17.06. The best "
                 "lineup wins this game by 11.88. The median carried him to 1-1 by 0.90 instead."},
        {"title": "Below Zero",
         "winner": "FreeGucci",
         "line": "DJ Moore: minus one rushing yard, zero catches, minus 0.10 fantasy points. A "
                 "player on bye scores zero, which would have been an upgrade. Nishil started one "
                 "who played."},
        {"title": "The Least Watchable 4-0 On Record",
         "winner": "Kim Jong Nate",
         "line": "Second straight perfect lineup. One roster move all season. Scores of 118.44 "
                 "and 126.46, no bench regret, no drama, no fun. Undefeated."},
        {"title": "Bench Him Again, I Dare You",
         "winner": "Good Will Hunting",
         "line": "Denzel Boston, $1: 12.9 on the bench in Week 1, 18.0 on the bench in Week 2. "
                 "That is 30.9 points and zero starts. Will spent $35 on Romeo Doubs instead, and "
                 "Doubs scored 11.1."},
        {"title": "Doubled",
         "winner": "Bend The Knee 🐲🔥",
         "line": "168.86 against 82.22. The margin, 86.64, was bigger than the losing team's "
                 "entire score. A perfect lineup, one week after starting a quarterback who threw "
                 "for 13 yards."},
    ],

    "waiver_note": (
        "Week 3 waivers process Tuesday night. Everything above already happened; none of it is "
        "a recommendation. Figure out your own roster. Judging by the table up top, some of you "
        "should start soon."
    ),
}


WEEK3 = {
    "headline": "The Median Was Decided By Fifty-Two Cents. Everything Else Was Worse.",
    "kicker": "(week 3, corrected: it was two cents until Yahoo took half a tackle off Fred Warner)",
    "lede": (
        "The median this week was 120.70. Barrett (A dad) scored 120.96 and Nathan (Kim Jong Nate) "
        "scored 120.44, so one of them cleared it by 26 cents and the other missed it by 26 cents, "
        "and that quarter is the only reason Kim Jong Nate is no longer undefeated. This page used "
        "to say a penny; then Yahoo reviewed the tape and took half a tackle off Fred Warner. "
        "Barrett needed his quarter because he left 37.16 points on his own bench and lost his actual game by 0.46. "
        "Leo the Cleo is the last unbeaten team in the league. Four managers benched a quarterback "
        "who outscored the one they started, and one of them is Andrew, for the third week in a "
        "row. ShakeNBake scored the league low again. Fwamming Gwaggon won a game. Nobody is "
        "sure what to do with that."
    ),

    "games": {
        1: "Andrew has now started the wrong quarterback three weeks running. Week 1 it was Caleb "
           "Williams. Week 2 it was Dak Prescott. Week 3 it was Dak Prescott again: 18.94 on the "
           "bench, Jalen Hurts 13.62 in the lineup. He won anyway, by 0.46, which is smaller than "
           "the quarterback mistake and much smaller than the other guy's mistakes. Barrett "
           "started Pat Freiermuth (4.1) over Brock Bowers (23.6), started Tyler Bass (5.8), a "
           "kicker he picked up off the street on Tuesday, over Chris Boswell (14.3), and left "
           "Brian Robinson's 13.16 on the bench. His best lineup scores 158.12 and wins by 36.70. "
           "He lost by less than half a point, then beat the median by 0.26 and walked away 1-1 "
           "like nothing happened.",
        8: "Maclane scored 146.64, the high score of the week, and still managed to bench the "
           "Vikings defense: 24.76 points, six sacks and a return touchdown, sitting behind a "
           "Chiefs defense that scored 9.30. That is the second week running the Vikings have "
           "outscored his starting defense from the bench. It cost him 15.46 points and he won "
           "by 2.34, so this time it was free. Darrius lost it by the exact width of one swap: "
           "Keenan Allen 15.3 on the bench, Stefon Diggs 5.3 in the lineup, a difference of 10.00 "
           "points in a game decided by 2.34. Cameron Dicker, after two straight weeks of exactly "
           "2.00 points, kicked for 9.50 and nobody said thank you.",
        14: "Greg (IR) is 3-0 against his opponents and 0-3 against the median, which makes him "
            "the only manager in the league who has beaten every person he played and lost to "
            "arithmetic every single week. Brock Purdy threw four touchdowns for 31.28. Trey "
            "Smack, the kicker Greg claimed on waivers for $0, scored exactly 2.00, which means "
            "the Cameron Dicker curse did not end, it was traded. Greg is on 21 roster moves and "
            "has now added Ja'Kobi Lane twice. Will finally started Denzel Boston, the rookie who "
            "scored 30.9 on his bench in the first two weeks, and Boston scored 7.1. Terry "
            "McLaurin scored 16.7 on the same bench. Will's best lineup wins this game by 24.36.",
        10: "Chris is 6-0 and the last undefeated team in the league, and he got there by "
            "benching Tyler Shough's four touchdowns and 24.80 points to start Josh Allen for "
            "18.96. Jahmyr Gibbs scored 37.90 and covered for everything. Greg (Miley) is 0-6. "
            "He benched Matthew Stafford's 390 yards (22.90) to start Jared Goff (19.36), and he "
            "benched Bryce Young (14.64) as well, because Greg has three quarterbacks and a "
            "deep conviction that the one on the field should be the second best. His best "
            "lineup record for the season is 5-1. His real record is 0-6.",
        4: "Nathan played a clean game, beat Whole Milk by 27.28, and lost his undefeated record "
           "anyway, to the median, by 26 cents. The only change his best lineup makes is Chris "
           "Bell (8.7) for Malachi Fields (2.9). That is 5.80 points, and he needed 0.27. Anuj "
           "renamed his team from Talk Darty to Me to Whole Milk, then picked up Geno Smith on "
           "Tuesday and benched him on Sunday. Geno threw three touchdowns for 26.04. Baker "
           "Mayfield started and scored 12.28. The rebrand is 0-6 and already past its date.",
        13: "Jon, whose team the preseason model ranked first, won his first head-to-head game of "
            "the season. He did it while starting Adonai Mitchell at flex, a player Yahoo "
            "projected for zero points, who scored zero points, with Michael Mayer's 10.7 on the "
            "bench. He also spent $30 of FAAB on Rashod Bateman and benched him for 4.7. Bijan "
            "Robinson ran for 194 yards and none of that mattered. Abhishek scored 85.16, the "
            "lowest score in the league for the second week in a row. He is 0-26 in all-play "
            "over the last two weeks, which means that in fourteen days he has not outscored a "
            "single team in this league once. He made four free-agent adds between 8:49 and "
            "9:39 on Sunday morning and started one of them, Terrance Ferguson, at flex, for "
            "1.4, with Carnell Tate's 8.8 on the bench.",
        5: "Tom played a perfect lineup, scored 146.00, and beat FreeGucci by 56.34, the "
           "biggest margin of the week. Drake London caught nine balls for 194 yards. Tom has "
           "made two roster moves all season and is 5-1. Nishil started Drake Maye, who threw "
           "two interceptions and lost a fumble for 6.76, and benched Kalif Raymond (18.6) and "
           "Wan'Dale Robinson (15.2). He paid $9 for Emanuel Wilson on Tuesday and got 1.4 "
           "points on the bench. 1-5, 1-12 in all-play, eleven moves.",
    },

    "sections": {
        "awards": "Ten citations. Two of them are for 26 cents.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench.",
        "median": "Week 3's line was 120.70. A dad made it by 0.26. Kim Jong Nate missed it by "
                  "0.26. The top seven were separated from the bottom seven by 52 cents, and by two "
                  "cents until Yahoo's stat correction. Right of the line is a win.",
        "standings": "Week 3 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you.",
        "bench": "221.94 points of lineup regret this week, up from 194.22. Four benched "
                 "quarterbacks outscored the quarterback started in front of them. The personal "
                 "growth lasted one week.",
        "faab": "Tuesday's waivers and the week's free agents, audited: every dollar, what it "
                "bought, and what that player did the same Sunday. This is a receipt, not a "
                "shopping list. Nobody here is telling you who to pick up.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. Three weeks is a sample now. Plan your excuses accordingly.",
        "studs": "The best and worst individual starts of Week 3, measured against what Yahoo "
                 "thought they would do.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        10: "6-0 and the last unbeaten team in the league, on a week Chris benched four touchdown "
            "passes. Jahmyr Gibbs scored 37.9. The system still works when your running back is "
            "a cheat code too.",
        5: "Perfect lineup, 146.00, a 56-point win and two roster moves all season. Tom is doing "
           "the thing everybody else claims they are doing.",
        6: "Tied for the best all-play record in the league at 32-7 and lost this week by 2.34 "
           "with Keenan Allen's 15.3 on the bench. The unluckiest good team in the building.",
        2: "Lost by 0.46 with 37.16 points on the bench, the worst lineup efficiency in the "
           "league at 76.5 percent, then beat the median by 26 cents. Barrett is not good at "
           "this. Barrett is lucky at this.",
        4: "Undefeated for three weeks and then undone by 26 cents. The best lineup needed one "
           "swap worth 5.80. Nathan needed 0.27. The accountant finally missed a decimal.",
        1: "Started the wrong quarterback for the third straight week and won anyway, by 0.46. "
           "Three quarterbacks, three weeks, zero correct starts. The commissioner is on a "
           "streak.",
        8: "Scored the most points in the league and benched the defense that outscored his "
           "starting defense for the second week running. Up three spots. The Vikings would "
           "like to be considered.",
        14: "3-0 against his opponents, 0-3 against the median, 21 moves, one kicker who scored "
            "exactly 2.00. Greg has beaten everybody he has played and lost to a number every "
            "single week.",
        13: "Up five spots for his first head-to-head win, earned while starting a player "
            "projected for zero who scored zero. $30 of FAAB on Rashod Bateman, benched. The "
            "preseason number one is now merely below average.",
        3: "Finally started Denzel Boston and got 7.1, while Terry McLaurin scored 16.7 on the "
           "bench. The best lineup wins this game by 24.36. Will has discovered the exact "
           "opposite of timing.",
        11: "0-6. The best-lineup version of this team is 5-1, the biggest lineup tax in the "
            "league. Benched 390 passing yards this week. One roster move all season, and "
            "somehow that is also too many.",
        12: "League low for the second week running, 0-26 in all-play over two weeks, four "
            "Sunday-morning pickups in fifty minutes. The man who runs this website now has "
            "the worst recent form in it.",
        7: "Drake Maye: two interceptions, a lost fumble, 6.76 points. Two receivers on the bench "
           "scored 33.8 between them. 1-12 in all-play and eleven moves to show for it.",
        9: "Renamed from Talk Darty to Me to Whole Milk, then benched Geno Smith's three "
           "touchdowns two days after picking him up. 0-6. The new name has already gone off.",
    },

    "awards": [
        {"title": "Twenty-Six Cents",
         "winner": "Kim Jong Nate",
         "line": "Median: 120.70. Nathan: 120.44. First loss of the season, by a quarter and a "
                 "penny, in a week he won his actual game by 27.28. Chris Bell scored 8.7 on his "
                 "bench."},
        {"title": "Also Twenty-Six Cents",
         "winner": "A dad",
         "line": "Lost the matchup by 0.46 with Brock Bowers' 23.6 on the bench, then cleared "
                 "the median by 0.26 to stay 1-1. The worst lineup in the league bought itself "
                 "a win with loose change."},
        {"title": "Any Quarterback But That One, Part III",
         "winner": "Hail Mary",
         "line": "Caleb Williams in Week 1. Dak Prescott in Week 2. Dak Prescott in Week 3, "
                 "18.94 on the bench while Jalen Hurts scored 13.62. Three weeks, three wrong "
                 "quarterbacks, and somehow a 4-2 record."},
        {"title": "Beat Everyone, Lost To A Number",
         "winner": "The Injured Reserved",
         "line": "3-0 head-to-head. 0-3 against the median. Greg has beaten every manager "
                 "he has faced and lost to the middle of the league every single week."},
        {"title": "Picked Him Up To Bench Him",
         "winner": "Whole Milk 🥛",
         "line": "Geno Smith, added Tuesday, benched Sunday: 321 yards, three touchdowns, 26.04. "
                 "The highest-scoring bench player in the league, on a team that just renamed "
                 "itself after a dairy product."},
        {"title": "Bench Defense Of The Year (So Far)",
         "winner": "Mac Daddy",
         "line": "Vikings on the bench: 24.76, six sacks and a return touchdown. Chiefs in the "
                 "lineup: 9.30. Second week running. Won by 2.34 anyway, which only encourages "
                 "him."},
        {"title": "$30 For The Bench",
         "winner": "Fwamming Gwaggon",
         "line": "The biggest FAAB bid of the week, $30 on Rashod Bateman, who sat on the bench "
                 "and scored 4.7. The flex spot went to Adonai Mitchell: projected zero, scored "
                 "zero, exactly as advertised."},
        {"title": "Zero For Twenty-Six",
         "winner": "ShakeNBake",
         "line": "League low in Week 2, league low in Week 3, and in all-play across both he "
                 "has beaten nobody: 0-26. Four free agents added on Sunday morning. One of them "
                 "started at flex and scored 1.4."},
        {"title": "The Five-Win Bench",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Best lineup record 5-1. Real record 0-6. This week's bench: Matthew Stafford, "
                 "390 yards. Greg has made one roster move all season and not one correct "
                 "start decision that we can find."},
        {"title": "Nothing To Report",
         "winner": "The Asshouse Always Wins",
         "line": "Perfect lineup. 146.00. A 56.34-point win. Two moves all season. This award "
                 "exists so the rest of you can see what it looks like."},
    ],

    "waiver_note": (
        "Week 4 waivers process Tuesday night. Everything above already happened; none of it is "
        "a recommendation. Figure out your own roster. Start the quarterback who scores more "
        "points. That one is free."
    ),
}

WEEK4 = {
    "headline": "Brian Robinson Has Spent Four Weeks On The Bench And Improved Every Single Week",
    "kicker": "(week 4: 5.66, 7.70, 13.16, 25.20)",
    "lede": (
        "Brian Robinson has been on Barrett's bench for every week of this season, and his score "
        "has gone up every single week: 5.66, 7.70, 13.16, 25.20. This week he ran for three "
        "touchdowns. On the bench. Barrett started Ladd McConkey instead, who scored zero, and "
        "won anyway, because Barrett always wins anyway. The median hit 131.64, the highest line "
        "of the season. A dad cleared it by 56 cents and ShakeNBake missed it by 56 cents with "
        "15.96 points of Jaylin Noel on the bench. Kim Jong Nate spent $93 of FAAB in one night "
        "and has $7 left for the next thirteen weeks. Andrew finally started the right "
        "quarterback and lost by 52 points. Whole Milk played a perfect lineup and is 0-8. "
        "Leo the Cleo is 8-0 and has spent five dollars all year."
    ),

    "games": {
        5: "Tom played a perfect lineup for the second week running, scored 168.68, the high of "
           "the week, and needed every point of it. Greg (IR) scored 166.30, the highest losing "
           "score of the season by 19.02, and went 12-1 in all-play: he beat every team in the "
           "league except the one he was playing. Emanuel Wilson scored 26.5 at Tom's flex. Tom "
           "paid $7 for him. Last week Nishil paid $9 for the same man and got 1.4 on the bench. "
           "Greg's fix was sitting right there: Roman Wilson, a $0 waiver claim, 15.9 on the "
           "bench, over Juwan Johnson's 8.9 at flex. That is 7.00 points in a game decided by "
           "2.38. For three weeks Greg beat every opponent and lost to the median. This week he "
           "beat the median and lost to his opponent. He has also now added Tyler Goodson twice.",
        8: "Abhishek lost this by 6.28 and missed the median by 0.56, and the fix was one swap: "
           "Jaylin Noel, 114 return yards and 15.96 points on the bench, for Makai Lemon, 4.2 at "
           "flex. That is 11.76 points and a 2-0 week, in a league that pays for return yards, "
           "run by the man who keeps telling everyone it pays for return yards. Meanwhile "
           "KaVontae Turpin, who sat on ShakeNBake's bench in Week 1 before being released, "
           "returned 194 yards for Maclane and scored 9.76 in this exact game. Saquon Barkley, "
           "$52 at auction, ran for 8 yards. Maclane started Garrett Wilson (4.2) and a Friday "
           "free agent, DeMario Douglas (2.5), with Tyler Allgeier's 11.9 on the bench, and won "
           "anyway. Cameron Dicker kicked 115 yards of field goals for 13.50. The curse has left "
           "the building.",
        2: "Brian Robinson has been on Barrett's bench every week of the season. 5.66, 7.70, "
           "13.16, 25.20. This week he ran for three touchdowns, from the bench, while Barrett "
           "started Ladd McConkey at flex, who did not record a single stat and scored 0.00. "
           "Barrett won by 11.16 anyway because Kenneth Walker ran for 177 yards, then cleared "
           "the median by 0.56, after clearing it by 0.26 last week. Anuj, meanwhile, played a "
           "perfect lineup. Every start correct, 100.0 percent efficiency, Puka Nacua 24.2. He "
           "lost both games and is 0-8. He also paid $10 for Case Keenum on Wednesday, who is "
           "already off the roster.",
        4: "Nathan spent $93 of FAAB in a single waiver run on Wednesday morning: $75 on Ollie "
           "Gordon II and $18 on Kenyon Sadiq. Gordon scored 18.0 at flex, which is fine. Sadiq "
           "started at the other flex and scored 0.00, which is $18 for nothing. Nathan has $7 "
           "left, it is the first week of October, and there are thirteen weeks to go. He also "
           "left Tyquan Thornton on the bench, a free agent Yahoo projected for zero, who caught "
           "two touchdowns for 26.6. Nathan's best lineup scores 173.00, higher than anybody's "
           "actual score this week. He won by 16.80 anyway, because CeeDee Lamb caught 17 balls. "
           "Nishil got 27.16 out of Drake Maye and 19.4 out of a $3 T.J. Hockenson and still "
           "lost, because his kicker, Chase McLaughlin, scored exactly 2.00, and because after "
           "Kalif Raymond scored 7.7 and then 18.6 on his bench, Nishil finally started him. 2.24.",
        13: "Jon won his matchup and still went 1-1, the only manager this week to beat his "
            "opponent and lose to arithmetic. He paid $20 for Sam Darnold on Wednesday, benched "
            "him for Bo Nix, and Darnold outscored Nix by 0.76. Courtland Sutton caught one ball "
            "for four yards. Will scored 99.52, the lowest score in the league, and went 0-13 in "
            "all-play. Joe Burrow threw for 428 yards and it barely registered, because Ja'Marr "
            "Chase ($63) scored 4.2, Josh Downs 3.1 and Dalton Kincaid 1.2, while Romeo Doubs "
            "caught two touchdowns on the bench for 20.8. Will's best lineup scores 122.32 and "
            "wins this game. His season lineup regret is 86.88 points, the worst in the league.",
        11: "Greg (Miley) went 2-0 for the first time this season, behind Tetairoa McMillan's 14 "
            "catches, 192 yards and 40.2 points, the best start of the week, plus three Javonte "
            "Williams touchdowns. Naturally he still started the wrong quarterback: Bryce Young "
            "21.46, Jared Goff 21.48 on the bench. Two cents. He also started Rashee Rice at flex "
            "for 0.00. Darrius lost by 27.34 and would have won by 0.34 with his own bench: Alvin "
            "Kamara scored 20.3 and DK Metcalf 15.0 there, while Parker Washington (1.62), "
            "Stefon Diggs (6.0) and Travis Kelce (2.5) played. Darrius has the third-most points "
            "in the league and a 4-4 record.",
        10: "Chris is 8-0. Kyren Williams scored 32.7, Malik Nabers 21.2, and the Packers, picked "
            "up as a free agent at 11:19 on Sunday morning, scored 12.42. Chris has spent $5 of "
            "FAAB all season. Andrew, for the first time this year, started the right "
            "quarterback: Dak Prescott 18.10, Jalen Hurts 13.52 on the bench. He was rewarded "
            "with 100.02 points, a 52.42-point loss, the biggest of the week, and an 0-2. He "
            "benched Isaiah Williams' 15.18, a receiver he has now picked up twice, to start "
            "Bucky Irving for 6.1. Jeremiyah Love scored 6.0. The lesson Andrew learned this "
            "week is that doing it right does not help.",
    },

    "sections": {
        "awards": "Thirteen citations, one for every team except Mac Daddy, who is under "
                  "investigation.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench.",
        "median": "Week 4's line was 131.64, the highest of the season. A dad made it by 0.56. "
                  "ShakeNBake missed it by 0.56. Greg (IR) lost his game and finally beat the "
                  "median; Jon won his game and lost to it. Right of the line is a win.",
        "standings": "Week 4 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you.",
        "bench": "192.64 points of lineup regret this week, down from 221.94. Progress, unless "
                 "you are one of the three managers who started a player who scored zero.",
        "faab": "Every dollar of Week 4, audited. $93 of it was Nathan's. Tom paid $7 for the "
                "player Nishil paid $9 for last week and got 25.1 more points out of him. This is "
                "a receipt, not a shopping list.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. A.J. Brown is now costing Jon $10.98 a point.",
        "studs": "The best and worst starts of Week 4, measured against what Yahoo thought they "
                 "would do. Three starters scored zero. Two of them cost more than $25.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        10: "8-0, a 52.42-point win, and $95 of FAAB still in the drawer. Chris has spent five "
            "dollars all season and has not lost a game. The rest of you are paying retail.",
        5: "Perfect lineup for the second straight week, 168.68, 13-0 in all-play. Bought Emanuel "
           "Wilson for $7, the guy Nishil paid $9 for and benched, and got 26.5. Tom is shopping "
           "at FreeGucci's garage sale.",
        2: "7-1. Cleared the median by 0.26, then by 0.56. Started a receiver who scored zero. "
           "Benched a three-touchdown running back for the fourth straight week. If luck is a "
           "skill, Barrett is a first-ballot Hall of Famer.",
        4: "$93 of FAAB in one night: $75 on Ollie Gordon (18.0), $18 on Kenyon Sadiq (started, "
           "0.00). $7 left in the first week of October. Left 26.6 on the bench and won by 16.80 "
           "anyway. Nathan's budget is gone and so is his margin for error.",
        8: "Up two spots to 5-3. KaVontae Turpin, cut by ShakeNBake, returned 194 yards in a "
           "6.28-point win over ShakeNBake, and Cameron Dicker finally kicked like a person. "
           "Revenge, served by somebody else's former player.",
        6: "Down three spots. Third-most points in the league, 4-4, the worst luck in the "
           "building. This week it was not luck: Kamara 20.3 and Metcalf 15.0 on the bench, "
           "Parker Washington 1.62 in the lineup. The best lineup wins by 0.34.",
        14: "166.30, the highest losing score of the season by 19 points. First median win of the "
            "year, in the first week he lost a matchup. Roman Wilson's 15.9 sat on the bench in a "
            "2.38-point loss. 26 moves, Tyler Goodson twice.",
        1: "Started the right quarterback for the first time all season, scored 100.02 and lost "
           "by 52.42. Andrew finally learned the lesson, and the lesson was a lie.",
        11: "First 2-0 week of the year, behind Tetairoa McMillan's 40.2. Benched Jared Goff "
            "(21.48) to start Bryce Young (21.46). Wrong by two cents, which for Greg counts as a "
            "breakthrough.",
        13: "Won the matchup, lost to the median. Paid $20 for Sam Darnold, benched him, watched "
            "him outscore Bo Nix by 0.76. A.J. Brown, season to date: $45, 4.1 points.",
        12: "Missed the median by 0.56 and lost by 6.28 with Jaylin Noel's 114 return yards on "
            "the bench. Saquon Barkley, $52, scored 1.5. Up a spot only because the people below "
            "him are worse at this.",
        3: "League low, 99.52, 0-13 in all-play. Joe Burrow threw for 428 yards and Ja'Marr Chase "
           "($63) caught three balls for 27. Worst season lineup regret in the league: 86.88.",
        9: "0-8. Played a perfect lineup this week, every call correct, and lost both games. The "
           "lineup was never the problem. $10 on Case Keenum, already gone.",
        7: "14th of 14. Kalif Raymond scored 7.7, then 18.6, on the bench, so Nishil finally "
           "started him: 2.24. Chase McLaughlin kicked exactly 2.00. The curse has a new address.",
    },

    "awards": [
        {"title": "Four Weeks Of Bench Growth",
         "winner": "A dad",
         "line": "Brian Robinson on Barrett's bench: 5.66, 7.70, 13.16, 25.20. Three rushing "
                 "touchdowns this week. Ladd McConkey started instead and scored 0.00. Barrett "
                 "won by 11.16 and will learn nothing."},
        {"title": "Ninety-Three Dollars, One Night",
         "winner": "Kim Jong Nate",
         "line": "$75 on Ollie Gordon II and $18 on Kenyon Sadiq, both processed at 4:19 on "
                 "Wednesday morning. Sadiq started and scored 0.00. $7 left for thirteen weeks."},
        {"title": "Highest-Scoring Loser Of The Season",
         "winner": "The Injured Reserved",
         "line": "166.30 points and 12-1 in all-play. The one team that beat him was the one he "
                 "played. Roman Wilson's 15.9 on the bench was the game."},
        {"title": "The Two-Cent Quarterback",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Bryce Young 21.46 in the lineup, Jared Goff 21.48 on the bench. Last week Greg "
                 "benched 390 yards. This week he was wrong by two cents. Growth."},
        {"title": "Did Everything Right",
         "winner": "Whole Milk 🥛",
         "line": "Perfect lineup. 100.0 percent efficiency. 0-2 for the week, 0-8 for the season. "
                 "This award is a sympathy card."},
        {"title": "Did Everything Right, Part II",
         "winner": "Hail Mary",
         "line": "Started the right quarterback for the first time in four weeks. Scored 100.02 "
                 "and lost by 52.42, the biggest beating of the week. Back to guessing, Andrew."},
        {"title": "Garage Sale Of The Week",
         "winner": "The Asshouse Always Wins",
         "line": "Emanuel Wilson: $9 and 1.4 points on Nishil's bench in Week 3. $7 and 26.5 "
                 "points in Tom's flex in Week 4. Same player, same price range, different "
                 "manager."},
        {"title": "Return To Sender",
         "winner": "ShakeNBake",
         "line": "Jaylin Noel on the bench: 114 return yards, 15.96 points. Makai Lemon at flex: "
                 "4.2. KaVontae Turpin, his Week 1 bench guy, returned 194 yards against him for "
                 "Mac Daddy. Lost by 6.28, missed the median by 0.56."},
        {"title": "Started Him Too Late",
         "winner": "FreeGucci",
         "line": "Kalif Raymond on the bench: 7.7, then 18.6. Kalif Raymond in the lineup: 2.24. "
                 "Also Chase McLaughlin, 2.00, the kicker curse's new address."},
        {"title": "Bought A Quarterback To Bench Him",
         "winner": "Fwamming Gwaggon",
         "line": "$20 on Sam Darnold, benched for Bo Nix, outscored Bo Nix by 0.76. Won the game, "
                 "lost to the median, finished 1-1 on a coin he paid for."},
        {"title": "Undefeated On Five Dollars",
         "winner": "Leo the Cleo",
         "line": "8-0. $5 of FAAB spent all season. Grabbed the Packers at 11:19 on Sunday "
                 "morning and got 12.42. Some people just get to have nice things."},
        {"title": "Zero And Thirteen",
         "winner": "Good Will Hunting",
         "line": "99.52, the league low, and not one team in the league outscored. Joe Burrow "
                 "threw for 428 yards. Romeo Doubs caught two touchdowns on the bench."},
        {"title": "The Thirty-Four-Cent Bench",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Best lineup beats Miley by 0.34. Actual lineup lost by 27.34. Kamara and "
                 "Metcalf on the bench, Parker Washington's 1.62 on the field."},
    ],

    "waiver_note": (
        "Week 5 waivers process Tuesday night. Nathan has $7. Everybody else, see above. None "
        "of this is advice. Start Brian Robinson, Barrett. Or don't. We will be here either way."
    ),
}

WEEK5 = {
    "headline": "They Finally Started Brian Robinson. He Scored 4.04.",
    "video": {
        "src": "video/2026-wk05.mp4",
        "poster": "video/2026-wk05.jpg",
        "seconds": 44,
        "title": "Week 5 in 44 seconds",
        "blurb": "All fourteen teams, the $15 quarterback on the bench, the perfect lineup made "
                 "of byes and a 10-0 team nobody can touch. Sound on.",
    },
    "kicker": "(week 5: 5.66, 7.70, 13.16, 25.20 on the bench, 4.04 in the lineup)",
    "lede": (
        "For four weeks Brian Robinson improved on Barrett's bench: 5.66, 7.70, 13.16, 25.20. "
        "This week Barrett finally started him. He scored 4.04. Barrett also started Oronde "
        "Gadsden at flex, a free agent picked up at 1:34 on Sunday afternoon, who scored 0.00, "
        "the second straight week a Barrett flex has scored nothing. He went 2-0 anyway and is "
        "9-1, because Barrett always gets away with it. The median hit 138.60, the highest line of "
        "the season for the second week running. Tom cleared it by 42 cents and Will, the man he "
        "was playing, missed it by 42 cents. Will paid $15 for Matthew Stafford at 3:19 on Sunday morning, benched "
        "him, and lost by 0.84 while Stafford threw for 383 yards. Anuj won his first game of "
        "the season, against a number. Greg (Miley) played a perfect lineup because his entire "
        "bench was on bye. Leo the Cleo is 10-0."
    ),

    "games": {
        5: "Will paid $15 for Matthew Stafford on waivers, processed at 3:19 on Sunday morning, "
           "then benched him for Joe Burrow. Stafford threw for 383 yards and three touchdowns, "
           "27.32 points, on the bench. Burrow scored 24.60. In Week 3 Greg (Miley) benched "
           "Stafford's 390 yards. Two managers, two benchings, 773 yards nobody started. The "
           "quarterback was not even the worst of it: Denzel Boston caught a touchdown for 12.62 "
           "on the bench and Terry McLaurin scored 10.2 there, while KC Concepcion (1.0) and "
           "Romeo Doubs (2.1) started. Boston for Concepcion alone wins this game. Will's best "
           "lineup scores 160.62 and wins by 21.60. Stafford for Burrow alone wins it. Instead he lost "
           "by 0.84, missed the median by 0.42 and went 0-2. Tom paid $9 for Jacoby Brissett with Patrick Mahomes on bye, got "
           "25.78, cleared the median by 0.42 and is 9-1. Tom's waiver receipts this season: $7 "
           "for Emanuel Wilson, $9 for Brissett, both started, both paid.",
        8: "Maclane spent $66 of FAAB in one waiver run on Wednesday morning: $41 on Keon "
           "Coleman, $21 on Dohnte Meyers and $4 on Aaron Rodgers. The $4 quarterback threw three "
           "touchdowns for 22.00. The $41 receiver scored 7.2. The $21 receiver sat on the bench "
           "and scored 7.36. Maclane has $16 left. He scored 113.38, the fourth-lowest score of "
           "the week, missed the median by 25.22, and still won his game, because he drew Jon. "
           "Jon started Bo Nix (7.92) over Sam Darnold (10.30) for the second straight week, the "
           "$20 quarterback he bought to bench. Kendrick Bourne, a Wednesday free agent, scored "
           "9.5 on the bench and Rashod Bateman 8.7, while David Montgomery ($23) scored 1.1 and "
           "Brian Thomas Jr. scored 1.0, all of it from one solo tackle. T.J. Watt scored zero. "
           "Jon's best lineup scores 124.00 and wins by 10.62. Jaylen Warren scored 34.8 and it "
           "was nowhere near enough.",
        2: "Four weeks of Brian Robinson on the bench: 5.66, 7.70, 13.16, 25.20. Week 5, Barrett "
           "finally started him: 4.04, on sixteen rushing yards. The bench was the only thing "
           "holding him together. Barrett also picked up Oronde Gadsden on Sunday afternoon and "
           "started him at flex for 0.00, the second week in a row a Barrett flex has scored zero "
           "(Ladd McConkey, who did it last week, scored 0.00 again from the bench). Kendre Miller "
           "scored 9.0 on the bench. Barrett won by 8.10 and cleared the median by 0.92, after "
           "clearing it by 0.26 and then 0.56. He is 9-1 and nobody can explain it. Nishil got "
           "39.46 out of Drake Maye, the best start of the week, and lost both games anyway. He "
           "started the Commanders, a Wednesday free agent, for 9.86 while the Seahawks scored "
           "14.52 on his bench. He paid $21 for Will Shipley (7.8). Chase Brown ($44) scored 5.5. "
           "Nishil is 1-9 and 0-5 against the median.",
        10: "Chris is 10-0, went 13-0 in all-play and posted the high score of the week, 156.98. "
            "Jahmyr Gibbs scored 37.2 and Josh Allen ran for 121 yards. Chris has spent $5 of "
            "FAAB all season and claimed two more players this week for $0. Anuj scored 146.36, "
            "the fourth-highest score of the week, went 10-3 in all-play, and lost to the one "
            "team that mattered. He still won his first game of the season, against the median, "
            "by 7.76. Puka Nacua caught 17 balls. Anuj also picked up Jauan Jennings at 12:06 on "
            "Sunday and started him at flex: 0.00. His best lineup scores 149.76 and still loses. "
            "1-9. The milk has turned into something that resembles a team, a week too late to "
            "matter against this opponent.",
        1: "Andrew started the right quarterback for the second week running: Dak Prescott 14.64, "
           "Jalen Hurts 13.00 on the bench. This time it paid. Bucky Irving scored 32.5, "
           "Christian Watson 30.3, and Andrew went 2-0 for the first time since Week 3. He found "
           "new places to hide points instead: J.K. Dobbins 14.4 and Kyle Pitts 12.7 on the bench, "
           "Jeremiyah Love 2.2 at flex and Harold Fannin 0.9 at tight end. 24.00 points of regret, "
           "the most in the league, in a 12.52-point win. Darrius missed the median by 0.58 and "
           "went 0-2. His best lineup clears it: Keenan Allen's 7.0 on the bench for DK Metcalf's "
           "3.8, Jaylen Wright's 3.22 for RJ Harvey's 0.7. Darrius has scored 691.40 points, the "
           "second most in the league, and is 4-6. His best-lineup record is 8-2. He has the "
           "worst luck in the league, and this week he helped it.",
        12: "Greg (Miley) played a perfect lineup: 100.0 percent efficiency, every call correct. "
            "That is because his entire bench was on bye. Tetairoa McMillan, Rashee Rice, Brycen "
            "Tremayne, Bryce Young and Jalen Coker scored zero between them and could not have "
            "been started if he tried. He even started the right quarterback, Jared Goff 28.94, "
            "because Bryce Young was not playing. Remove Greg's choices and he gets every one "
            "right. He scored 108.10 and lost by 37.20. Abhishek snapped a run of three straight "
            "0-2 weeks behind Isaiah Likely, 11 catches and two touchdowns for 26.9, and Mike "
            "Evans' 23.8. He still found a way: Carnell Tate, 8.8 on his bench in Week 3, started "
            "at flex this week and scored 1.1, with Josh Cameron's 7.52 on the bench. Dameon "
            "Pierce, a Saturday free agent, started and scored 3.16.",
        4: "The biggest margin of the week. Jayden Daniels ran for two touchdowns and 33.26 and "
           "Nathan played a 99.3 percent lineup, with CeeDee Lamb's 1.9 the only stain. Kenyon "
           "Sadiq, the $18 tight end who scored 0.00 as a starter last week, scored -0.70 on the "
           "bench this week. Benching him was the best call Nathan made. 9-1, 5-0 head to head, "
           "$7 of FAAB, none of it spent. Greg (IR) went from 12-1 in all-play last week to 0-13 "
           "this week, the league low at 104.30. He started Roman Wilson, the receiver whose 15.9 "
           "on the bench cost him last week, and Roman Wilson scored 0.00. He paid $8 for Blake "
           "Corum and benched him for 14.7. He paid another $8 for Adonai Mitchell, the player "
           "Jon started in Week 3 for exactly zero, and Mitchell scored zero again. Greg is on 32 "
           "moves. His best lineup scores 122.90 and still goes 0-2.",
    },

    "sections": {
        "awards": "Fourteen citations, one per team. Leo the Cleo's is a formality.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench.",
        "median": "Week 5's line was 138.60, the highest of the season for the second straight "
                  "week. Tom made it by 0.42. Will, his opponent, missed it by 0.42. Anuj lost his game and "
                  "won his first game of the year here; Maclane won his game and lost here by "
                  "25.22. Right of the line is a win.",
        "standings": "Week 5 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you. Neither, "
                     "it turns out, does a bench full of byes.",
        "bench": "129.24 points of lineup regret this week, down from 192.64. The cleanest week "
                 "of the season, and it still included a 383-yard quarterback on a bench.",
        "faab": "Every dollar of Week 5, audited. Maclane spent $66 of it in one run. Will spent "
                "$15 on a quarterback to bench. Greg (IR) made six adds. This is a receipt, not a "
                "shopping list.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. A.J. Brown: $45, 4.1 points, still $10.98 a point.",
        "studs": "The best and worst starts of Week 5, measured against what Yahoo thought they "
                 "would do. CeeDee Lamb cost $52 and caught two balls for nine yards.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        10: "10-0, 13-0 in all-play, the high score of the week and $95 of FAAB still unspent. "
            "Nobody in this league has figured out how to make Chris spend money or lose a game.",
        5: "9-1. Paid $9 for Jacoby Brissett with Mahomes on bye and got 25.78. Cleared the median "
           "by 0.42. Tom's waiver receipts: $7 Emanuel Wilson, $9 Brissett, both starters, both hits.",
        2: "9-1. Finally started Brian Robinson: 4.04. Started a Sunday free agent at flex: 0.00. "
           "Cleared the median by 0.92. Barrett does everything wrong in the most profitable way "
           "available.",
        4: "9-1, 5-0 head to head, $7 of FAAB and no plans for it. Benched Kenyon Sadiq for -0.70, "
           "the best $18 decision of his season.",
        1: "Right quarterback two weeks running, 2-0, up three spots. Also 24.00 points of bench "
           "regret, the most in the league. Andrew plugged one leak and drilled two more.",
        6: "691.40 points, second most in the league, 4-6. Missed the median by 0.58 with Keenan "
           "Allen on the bench again. Best-lineup record 8-2. The best team nobody is scared of.",
        8: "$66 of FAAB in one night, 113.38 points, and a win, because the schedule handed him "
           "Jon. 1-1 on the week, $16 left, down two spots.",
        12: "First 2-0 since Week 1, behind Isaiah Likely's 26.9. Still started Carnell Tate for "
            "1.1. Up three spots. The man who runs this website is 4-6 and has started calling it "
            "a run.",
        14: "12-1 in all-play last week, 0-13 this week, league low. Started Roman Wilson after "
            "benching his 15.9 and got 0.00. 32 moves. $8 on Adonai Mitchell, the league's "
            "most reliable zero.",
        9: "First win of the season, against the median, by 7.76. Scored 146.36 and lost the "
           "game anyway. Jauan Jennings, Sunday pickup, started at flex: 0.00. 1-9.",
        3: "Paid $15 for Matthew Stafford, benched 383 yards, lost by 0.84. Boston and McLaurin on "
           "the bench too. Best-lineup record 7-3, real record 2-8. Will has built a good team "
           "and refuses to play it.",
        11: "Perfect lineup, 100.0 percent, because the whole bench was on bye. Scored 108.10 and "
            "lost by 37.20. Take away Greg's choices and he gets every one right. Still 2-8.",
        13: "Benched Sam Darnold for Bo Nix again, wrong again, by 2.38 this time. T.J. Watt "
            "scored zero. 1-12 in all-play. The preseason number one is now 13th.",
        7: "Drake Maye, 39.46, best start of the week. 0-2 anyway. Seahawks 14.52 on the bench. "
           "1-9 and 0-5 against the median. Nishil finally has a quarterback and nothing to "
           "put around him.",
    },

    "awards": [
        {"title": "Bench Graduate",
         "winner": "A dad",
         "line": "Brian Robinson on the bench: 5.66, 7.70, 13.16, 25.20. Brian Robinson in the "
                 "lineup: 4.04. Barrett finally listened and got charged for it. Still 2-0."},
        {"title": "Stafford, Benched Again",
         "winner": "Good Will Hunting",
         "line": "$15 on waivers at 3:19 on Sunday morning, benched by kickoff: 383 yards, three "
                 "touchdowns, 27.32. Lost by 0.84. Greg (Miley) benched Stafford's 390 yards in "
                 "Week 3. Will has now matched him."},
        {"title": "Perfect, Technically",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "100.0 percent efficiency. Every bench player on bye, so every decision made "
                 "itself. 108.10 points and a 37.20-point loss."},
        {"title": "Fifty-Eight Cents",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Missed the median by 0.58 with Keenan Allen's 7.0 on the bench. Second-most "
                 "points in the league. 4-6."},
        {"title": "Forty-Two Cents",
         "winner": "The Asshouse Always Wins",
         "line": "Cleared the median by 0.42 and won by 0.84, with Deebo Samuel's 3.5 at flex and "
                 "Khalil Shakir's 9.5 on the bench. The house got away with one."},
        {"title": "Sixty-Six Dollars, One Night",
         "winner": "Mac Daddy",
         "line": "$41 Keon Coleman (7.2), $21 Dohnte Meyers (7.36, benched), $4 Aaron Rodgers "
                 "(22.00). The cheapest one worked. $16 left for twelve weeks."},
        {"title": "Twelve And One, Then Zero And Thirteen",
         "winner": "The Injured Reserved",
         "line": "Last week he beat every team but one. This week he beat nobody. Started Roman "
                 "Wilson for 0.00 a week after benching his 15.9, and paid $8 for Adonai Mitchell "
                 "to score zero for a second franchise."},
        {"title": "First Win, Technically",
         "winner": "Whole Milk 🥛",
         "line": "Lost to the undefeated team by 10.62, beat the median by 7.76. A win is a win. "
                 "The first one took five weeks."},
        {"title": "Five Touchdowns, Zero Wins",
         "winner": "FreeGucci",
         "line": "Drake Maye: 374 yards, five total touchdowns, 39.46, the best start in the "
                 "league. FreeGucci went 0-2."},
        {"title": "Darnold Over Nix, The Sequel",
         "winner": "Fwamming Gwaggon",
         "line": "Benched the $20 quarterback for Bo Nix again. Darnold outscored him again, by "
                 "2.38. Best lineup wins by 10.62. Lost by 7.86."},
        {"title": "Right Quarterback, Wrong Everything Else",
         "winner": "Hail Mary",
         "line": "Dak over Hurts, correct for the second week running. Then 27.1 points of "
                 "Dobbins and Pitts on the bench while Love and Fannin started for 3.1."},
        {"title": "Snapped It",
         "winner": "ShakeNBake",
         "line": "Three straight 0-2 weeks, then a 2-0 by 37.20. Isaiah Likely, 26.9. Carnell "
                 "Tate, 8.8 on the bench in Week 3, started this week for 1.1."},
        {"title": "Ten And Oh",
         "winner": "Leo the Cleo",
         "line": "13-0 in all-play, the high score, $0 spent this week. Same award as last week, "
                 "two more wins."},
        {"title": "Best Bench Decision Of The Week",
         "winner": "Kim Jong Nate",
         "line": "Kenyon Sadiq, $18: 0.00 as a starter in Week 4, -0.70 on the bench in Week 5. "
                 "Nathan learns. Slowly, and only about tight ends."},
    ],

    "waiver_note": (
        "Week 6 waivers process Tuesday night. Maclane has $16, Nathan has $7, Chris has $95 and "
        "no reason to touch it. None of this is advice. Start Matthew Stafford, Will. Or don't. "
        "Somebody in this league will bench him either way."
    ),
}

WEEK6 = {
    "headline": "Kim Jong Nate Played A Perfect Lineup. It Scored 81.54.",
    "video": {
        "src": "video/2026-wk06.mp4",
        "poster": "video/2026-wk06.jpg",
        "seconds": 42,
        "title": "Week 6 in 42 seconds",
        "blurb": "All fourteen teams, a perfect lineup that lost, an empty roster spot, a 26.96 "
                 "quarterback on the bench of a 12-0 team. Sound on.",
    },
    "kicker": "(100.0 percent efficiency, 2-11 in all-play, 0-2. Four of his bench players did not play.)",
    "lede": (
        "Nathan made every correct decision available to him and scored 81.54, because the "
        "decisions available to him were Austin Ekeler, Trevor Etienne and Brian Thomas Jr., "
        "all three picked up this week, all three started, 4.96 points between them. His bench "
        "was four players who did not play and an empty slot. First 0-2 week of his season. The median fell to "
        "113.97, the lowest line of the year, 24.63 below last week's. Greg (Miley) cleared it "
        "by 2.35 and Andrew missed it by 2.35, with Caleb Williams' 16.5 on his bench. Nishil "
        "made nine adds and still left his IDP slot empty. Jon finally started the right "
        "quarterback and scored the league low anyway. Chris benched a 26.96 quarterback and "
        "is 12-0. Barrett scored 170.18 and is 11-1. Abhishek played a perfect lineup too, and "
        "his was worth 164.80."
    ),

    "games": {
        5: "The closest game of the week, and nobody in it played well. Nathan scored 81.54 with "
           "a perfect lineup: Judkins, Tyler Warren, Ollie Gordon and Justin Jefferson, none "
           "of whom played, and one roster spot empty. So he started what he bought. Austin Ekeler, a Saturday "
           "free agent, 1.7. Trevor Etienne, a Sunday free agent, 3.26. Brian Thomas Jr., "
           "claimed for $0 after Jon cut him, 0.00 at flex, a week after scoring 1.0 for Jon "
           "from one solo tackle. Brandon Aubrey kicked one extra point: 1.0. Kenyon Sadiq "
           "started again: 1.7. Tom scored 95.16 and won by 13.62 with Derrick Henry ($45) at "
           "4.5 and Tyler Higbee, a Sunday pickup, at 2.2 in the flex. Tom missed the median by "
           "18.81, 3-10 in all-play, and is 10-2 on a five-game head-to-head streak. The house "
           "does not need to be good. It needs you to be worse.",
        8: "Maclane's $41 receiver finally paid: Keon Coleman, 13.9 and a touchdown. Then he "
           "started KaVontae Turpin at flex for 1.0, the same Turpin who sat on ShakeNBake's "
           "bench in Week 1 and returned 194 yards against him in Week 4. Rico Dowdle scored "
           "6.4 on the bench. Cameron Dicker made 53 yards of field goals for 5.3. None of it "
           "mattered, because Will is 2-10. Will finally started Matthew Stafford, after "
           "benching his 383 yards last week: 16.88. Then he did the receiver thing in reverse. "
           "Week 5: Romeo Doubs started for 2.1, Terry McLaurin (10.2) and Denzel Boston "
           "(12.62) on the bench. Week 6: McLaurin started for 3.2, Boston for 2.0, Doubs on "
           "the bench for 10.7. Will is not unlucky. He is perfectly wrong, on a one-week "
           "delay. 0-2, four straight losses, best-lineup record 7-5.",
        6: "Darrius went 2-0 and still left 39.5 points on his bench: Alvin Kamara 13.9, Stefon "
           "Diggs 13.4, Keenan Allen 12.2, while Michael Wilson (5.2) and Parker Washington "
           "(8.68) started. Keenan Allen has now been benched for 7.0 and 12.2 in back-to-back "
           "weeks. Darrius has the third-most points in the league, a 10-2 best-lineup record, a "
           "6-6 real one and the worst luck index in the league at -1.92. Anuj got 24.2 from Tre "
           "Tucker and 13.8 from Hunter Henry, a Thursday free agent, and lost by 32.10 anyway. "
           "He started Emmett Johnson at flex (5.4) with Jerry Jeudy (8.9) on the bench. Six "
           "straight head-to-head losses. 0-6 against actual teams, 1-5 against a number. 1-11.",
        2: "Barrett scored 170.18, the high score of the week, 13-0 in all-play, 98.7 percent "
           "efficient. Brian Robinson went back to the bench and scored 2.56 there, the first "
           "correct Brian Robinson decision of the season. Kenneth Walker 27.9. Chiefs, $4 on "
           "waivers, 15.74. He also paid $3 for Michael Pittman and sent him straight to IR, and "
           "$12 for Kimani Vidal to bench him. 11-1, 6-0 against the median, best-lineup record "
           "12-0. Greg (IR) lost by 45.80 and still went 1-1, because 124.38 was 10.41 above "
           "the lowest median of the season. Germie Bernard, $21 on waivers, started and scored "
           "20.2: the best FAAB dollar of the week. Blake Corum scored 13.0 on his bench, a week "
           "after scoring 14.7 on his bench. Juwan Johnson started at tight end for 0.00. 33 moves.",
        11: "Greg (Miley) played a perfect lineup for the second straight week. Last week it was "
            "because his whole bench was on bye. This week Cam Skattebo ($21) scored 0.00 at "
            "running back and the lineup was still perfect, because nobody on the bench could "
            "have replaced him. Trey Smack, picked up at 12:21 on Sunday, kicked for 11.8. "
            "Travis Hunter scored 19.9 in the IDP slot by catching a touchdown. 116.32, cleared "
            "the median by 2.35. Jon started Deshaun Watson, a Wednesday free agent, over Bo Nix: "
            "9.46 to 4.48. After two straight weeks of benching the wrong quarterback, Jon got one right. He scored "
            "68.94, the league low, 0-13 in all-play. Bijan Robinson ($69) scored 6.3 with "
            "minus eight receiving yards. Michael Mayer scored 14.0 on the bench while Rashod "
            "Bateman started at flex for 0.00. Chris Godwin, $21 on waivers, benched, 5.7. "
            "T.J. Watt scored 1.0, an improvement on last week.",
        10: "Chris benched Tyler Shough, who threw three touchdowns and ran one in for 26.96, and "
            "started Josh Allen, 18.30. Wrong by 8.66. He also had Jahmyr Gibbs on bye. He won "
            "by 50.12. Malik Nabers 25.5, the Saints, a Wednesday free agent, 17.62. 12-0, six "
            "straight, $95 of FAAB untouched. Nishil scored 75.04, 1-12 in all-play. He made "
            "nine adds this week and did not put anybody in his IDP slot. It sat empty all "
            "Sunday. He picked up Najee Harris at 9:11 on Sunday morning and started him: 0.20, "
            "on two rushing yards. Roschon Johnson, picked up Wednesday, scored 13.5 on the "
            "bench. Nishil is "
            "1-11, 0-6 against the median, and has made 30 moves to get there.",
        12: "Abhishek played a perfect lineup: 164.80, 100.0 percent, 12-1 in all-play, beaten "
            "only by Barrett. Trevor Lawrence threw four touchdowns for 28.34, the best start of "
            "the week. Jaylin Noel, projected for 5.99, scored 22.38 at flex. Carnell Tate, 1.1 "
            "at flex last week, scored 16.0. The 49ers and Evan Williams, both Wednesday free "
            "agents, both started. He also picked up Jordan Addison at 9:15 on Sunday morning, "
            "with the Vikings on bye. Andrew missed the median by 2.35 and Caleb Williams scored "
            "16.5 on his bench while Dak Prescott started for 13.02. The quarterback alone clears "
            "the median. Kyle Pitts caught two touchdowns on the bench for 20.5 while Harold "
            "Fannin started at tight end for 1.4. Last week: Pitts 12.7 on the bench, Fannin 0.9 "
            "starting. 24.68 points of regret, the most in the league for the second straight week.",
    },

    "sections": {
        "awards": "Fourteen citations. Three perfect lineups this week, and they finished 2-0, "
                  "2-0 and 0-2.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench.",
        "median": "Week 6's line was 113.97, the lowest of the season, a week after the highest. "
                  "Greg (Miley) made it by 2.35. Andrew missed it by 2.35 with a better "
                  "quarterback on his bench. Greg (IR) lost his game by 45.80 and got a win here "
                  "anyway; Tom won his game with 95.16 and lost here by 18.81. Right of the line "
                  "is a win.",
        "standings": "Week 6 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you. Players who "
                     "did not play do not either, which is how 81.54 rates as perfect.",
        "bench": "126.46 points of lineup regret this week, down from 129.24. Andrew and Nishil "
                 "account for 43.68 of it. Leo the Cleo benched the best quarterback on his own "
                 "roster and nobody could punish him for it.",
        "faab": "Every dollar of Week 6, audited. $70 spent, 40 adds. Germie Bernard ($21) "
                "returned 20.2. Chris Godwin ($21) returned 5.7 from the bench. Michael Pittman "
                "($3) went straight to IR. Nishil made nine of the 40 adds.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. A.J. Brown: $45, 8.3 points in six weeks, 4.2 of them this week from IR.",
        "studs": "The best and worst starts of Week 6, measured against what Yahoo thought they "
                 "would do. Bijan Robinson cost $69 and finished with minus eight receiving yards.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        10: "12-0, six straight. Benched Tyler Shough's 26.96 for Josh Allen's 18.30 and won by "
            "50.12. $95 of FAAB, still in the wrapper.",
        2: "170.18, the high score, 13-0 in all-play. Benched Brian Robinson at the right time "
           "for once. 11-1, 6-0 against the median, best-lineup record 12-0.",
        5: "Scored 95.16, 3-10 in all-play, missed the median by 18.81, and won anyway because "
           "Nathan scored 81.54. 10-2. Five straight head-to-head wins, at least one of them earned.",
        6: "2-0 with 39.5 points on the bench, Keenan Allen's 12.2 among them. Third-most points "
           "in the league, 6-6, best-lineup record 10-2, worst luck in the league.",
        12: "Perfect lineup, 164.80, 12-1 in all-play. Second straight 2-0. Also picked up a "
            "Viking on Sunday morning during the Vikings' bye. Up three spots.",
        8: "Keon Coleman finally earned some of his $41. KaVontae Turpin, at flex: 1.0. 2-0, four "
           "straight, 8-4 on $16 of FAAB.",
        4: "Perfect lineup, 81.54, 0-2. Started three players he picked up this week for 4.96 "
           "combined. First 0-2 of the season and a three-spot fall.",
        1: "Missed the median by 2.35 with Caleb Williams' 16.5 on the bench. Kyle Pitts' 20.5 "
           "too, again. Most bench regret in the league two weeks running. Down three.",
        14: "Lost by 45.80, beat the median by 10.41. Germie Bernard ($21) delivered 20.2. Blake "
            "Corum delivered 13.0 to the bench, again. 33 moves.",
        11: "Perfect lineup two weeks running, and this time it counted: 2-0. Cam Skattebo "
            "scored zero and it was still the best lineup available. Up two spots.",
        9: "Six straight head-to-head losses. Tre Tucker 24.2, Hunter Henry 13.8, Jeudy 8.9 on "
           "the bench. 1-11, and the milk is past its date.",
        3: "Started Stafford this week, benched Doubs this week, and Doubs scored the touchdown. "
           "Will makes every right decision exactly one week late. 2-10, four straight losses.",
        13: "Finally started the right quarterback, scored 68.94, 0-13 in "
            "all-play. Bijan ($69): 6.3. Mayer 14.0 on the bench, Bateman 0.00 at flex.",
        7: "Nine adds, 30 moves, an empty IDP slot. Started a Sunday-morning Najee Harris for "
           "0.20. 1-11, 0-6 against the median. Busiest manager in the league, least to show.",
    },

    "awards": [
        {"title": "Perfect, And Still 0-2",
         "winner": "Kim Jong Nate",
         "line": "100.0 percent efficiency, 81.54 points, 2-11 in all-play. Four bench players who "
                 "did not play, one empty slot, three new pickups started for 4.96 combined."},
        {"title": "Perfect, And Actually Good",
         "winner": "ShakeNBake",
         "line": "100.0 percent, 164.80, 12-1 in all-play. Jaylin Noel, projected for 5.99, at "
                 "flex for 22.38. The other perfect lineup this week lost by 13.62."},
        {"title": "Perfect, Again",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Second straight 100.0 percent week. Cam Skattebo scored zero in it. Cleared the "
                 "median by 2.35, which is the part that mattered."},
        {"title": "Benched The Wrong Quarterback, Won By Fifty",
         "winner": "Leo the Cleo",
         "line": "Tyler Shough 26.96 on the bench, Josh Allen 18.30 starting, Gibbs on bye. Won "
                 "by 50.12. 12-0. The rest of the league cannot even capitalize on his mistakes."},
        {"title": "The Quarterback Was On The Bench",
         "winner": "Hail Mary",
         "line": "Caleb Williams 16.5 on the bench, Dak Prescott 13.02 starting, median missed by "
                 "2.35. The swap alone clears it. Plus Kyle Pitts' two touchdowns, benched."},
        {"title": "Nobody At Linebacker",
         "winner": "FreeGucci",
         "line": "Nine adds in one week. The IDP slot stayed empty. Najee Harris, added at 9:11 "
                 "on Sunday and started: 0.20."},
        {"title": "One Week Late, Every Week",
         "winner": "Good Will Hunting",
         "line": "Benched Stafford's 27.32 last week, started his 16.88 this week. Started Doubs "
                 "for 2.1 last week, benched his 10.7 this week. 2-10."},
        {"title": "High Score, No Notes",
         "winner": "A dad",
         "line": "170.18, 13-0 in all-play, 98.7 percent. Benched Brian Robinson the one week he "
                 "deserved it. Best-lineup record 12-0."},
        {"title": "Right Quarterback, Wrong Everything",
         "winner": "Fwamming Gwaggon",
         "line": "Deshaun Watson over Bo Nix, correct by 4.98, after two weeks of Nix over the "
                 "better quarterback. League low 68.94. 0-13 in all-play."},
        {"title": "The Third Option",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Kamara 13.9, Diggs 13.4 and Keenan Allen 12.2 on the bench. Won both games "
                 "anyway. Best-lineup record 10-2, real record 6-6."},
        {"title": "Twenty-One Dollars Well Spent",
         "winner": "The Injured Reserved",
         "line": "Germie Bernard, $21 on waivers, started, 20.2. Lost by 45.80 and won the median "
                 "by 10.41. Corum on the bench for 13.0, again."},
        {"title": "Won With 95",
         "winner": "The Asshouse Always Wins",
         "line": "95.16 points, 3-10 in all-play, a 13.62-point win. Derrick Henry ($45), 4.5. "
                 "Ten wins, and the schedule is starting to look like a co-manager."},
        {"title": "Former Employee Of The Week",
         "winner": "Mac Daddy",
         "line": "KaVontae Turpin, cut by ShakeNBake, started at flex: 1.0. Keon Coleman, $41, "
                 "finally scored a touchdown. 2-0 on four straight wins."},
        {"title": "0-6",
         "winner": "Whole Milk 🥛",
         "line": "Six head-to-head games, six losses. Tre Tucker caught two touchdowns this week. "
                 "Lost by 32.10."},
    ],

    "waiver_note": (
        "Week 7 waivers process Tuesday night. Chris has $95 and a 12-0 record, so he will "
        "probably not bid. Nathan has $7 and a bench that did not play a down in Week 6. Nishil has $65 and, as of Sunday, an open IDP slot. None of this is advice."
    ),
}

WEEK7 = {
    "headline": "Whole Milk Won A Game. It Was Against The Guy Who Runs This Website.",
    "video": {
        "src": "video/2026-wk07.mp4",
        "poster": "video/2026-wk07.jpg",
        "seconds": 43,
        "title": "Week 7 in 43 seconds",
        "blurb": "All fourteen teams, two perfect lineups playing each other, a tie to the hundredth (since broken by a stat correction), "
                 "a receiver added on his own bye week twice, and the first Whole Milk win. Sound on.",
    },
    "kicker": "(85.48, league low, 0-13 in all-play. Anuj still went 1-1: the median sunk him by 1.41.)",
    "lede": (
        "Anuj lost his first six head-to-head games. In Week 7 he drew Abhishek, who scored 85.48, "
        "the league low, with Trevor Lawrence on bye, a quarterback picked up at 6:26 on Tuesday "
        "morning and 34.86 points of running backs on his bench. Anuj won by 35.66, then missed "
        "the median by 1.41 and went 1-1 anyway. Barrett cleared it by 1.41 and is 7-0 against it. "
        "Will played a perfect lineup and lost by 4.12 to Nathan, who also played a perfect lineup. "
        "Greg (Miley) played his third perfect lineup in a row. Andrew scored 169.12 and benched "
        "the better quarterback for the second straight week, the other one this time. Maclane "
        "and Jon scored 118.08 each, until Yahoo took a rushing yard off Bo Nix. Chris is 14-0."
    ),

    "games": {
        4: "Two perfect lineups, one game. Nathan picked up Kirk Cousins on Thursday afternoon with "
           "Jayden Daniels on bye and got 20.4. Quinshon Judkins, who did not play a down for him "
           "last week, scored 22.9. CeeDee Lamb, two catches for nine yards in Week 5, caught two "
           "touchdowns. Wan'Dale Robinson ($0) scored 2.7 at flex and Pat Freiermuth, a Saturday "
           "pickup, 3.0 at tight end, and both were still the best available, because four of "
           "Nathan's five bench players scored zero. 139.22 after Yahoo found Fred Warner another tackle and a forced fumble, 100.0 percent. Will matched him "
           "decision for decision: Joe Burrow started for 28.88 with Matthew Stafford's 18.5 on "
           "the bench, the first time Will has had two quarterbacks playing and started the "
           "better one. He paid $40 for DeMario Douglas, the biggest bid of the week, and benched him "
           "correctly for 3.8. KC Concepcion, 1.0 in Week 5, scored 20.2. The Jets defense, "
           "projected for 13.61, scored 3.7. 135.10, 100.0 percent, lost by 4.12. Will is finally "
           "on time and it did not help. The median saved him by 12.55. Five straight head-to-head "
           "losses, $10 of FAAB left.",
        10: "Chris had Josh Allen on bye, so Tyler Shough started and scored 14.82. Tony Pollard "
            "scored three touchdowns at flex, 36.00 on a 13.37 projection, the best start of the "
            "week. Chris picked up Colby Parkinson at 11:22 on Saturday, benched him for 8.3 and "
            "started Jake Ferguson at tight end for 0.00. Xavier Hutchinson scored 13.36 on the "
            "bench. 86.6 percent, cleared the median by 1.95, 14-0, seven straight. Greg (IR) "
            "picked up Jacoby Brissett at 3:58 on Saturday afternoon, benched him for 16.48 and "
            "started Brock Purdy, who threw two interceptions for 14.02. Adonai Mitchell started at "
            "flex and scored 0.00, the league's most reliable zero, still reliable. Jalen Coker "
            "scored 1.4 at the other flex, with Dylan Sampson (9.2) and Jonah Coleman ($3, 7.9) on "
            "the bench. Greg's best lineup scores 135.52 and wins by 11.02. Blake Corum finally "
            "started and scored 16.6. Four straight losses, 37 moves.",
        7: "Nishil filled his IDP slot this week. Alex Singleton, a $0 claim, scored 17.5 in it. "
           "Omar Cooper ($16) scored 21.0, Drake Maye 28.44, and Nishil won his first game against "
           "the median all season, by 7.93. Then the bench: Caleb Douglas, a Tuesday free agent, "
           "two catches, two touchdowns, 20.0, benched. Makai Lemon, picked up at 7:50 on Monday "
           "morning, benched, 16.2 that night. Roschon Johnson, who scored 13.5 on the bench last "
           "week, started this week and scored 1.3. 28.10 points of regret, the most in the "
           "league. Darrius played a 98.7 percent lineup and lost both games. Keenan Allen, benched "
           "for 7.0 and then 12.2, started at flex this week and scored 5.6. The Ravens allowed 35 "
           "and scored 3.18. Darrius has the third-most points in the league, a 6-8 record and "
           "the worst luck index in the league at -2.00.",
        11: "Greg (Miley) played his third straight perfect lineup. Cam Skattebo went from 0.00 "
            "last week to 19.6. Javonte Williams ran for 155 yards, Trey McBride scored 23.1 and "
            "Nick Bolton, a Saturday pickup, 8.5 in the IDP slot. 137.06, 12-1 in all-play. Greg's "
            "best-lineup record is 11-3 and his real one is 6-8, because the first four weeks still "
            "count. Maclane scored 118.08. So did Jon, to the hundredth, until Yahoo took a rushing yard "
            "off Bo Nix and made it 117.98. Both went 0-2, missing the median by 4.47 and 4.57. Maclane started Eddy Pineiro, a Friday "
            "pickup, with Cameron Dicker on bye: 3.0. He started the Colts (11.8) over the Vikings "
            "(12.16). Garrett Wilson scored 3.6. Tee Higgins scored 24.8 and it was nowhere near "
            "enough. The four-game winning streak is over.",
        2: "Barrett cleared the median by 1.41, the smallest margin of the week, and is 7-0 against "
           "it. Kenneth Walker ($43) scored 7.7, Xavier Worthy 2.6 and Matthew Golden 6.9, while "
           "Devaughn Vele scored 13.9 on the bench. Braelon Allen, $1 in the auction, scored 17.4. "
           "123.96 was enough because Tom scored 96.08, 1-12 in all-play, and missed the median by "
           "26.47. Derrick Henry ($45) ran for 45 yards. Tom paid $11 for Kyler Murray and started "
           "him over Patrick Mahomes, correct by 6.90, and it did not matter. The house went 0-2 for "
           "the first time all season and its five-game head-to-head streak is over. Barrett is "
           "13-1 and his best-lineup record is 14-0.",
        9: "Six head-to-head games, six losses. Then Anuj drew Abhishek. Geno Smith scored 24.48, "
           "Rhamondre Stevenson 20.0, Tre Tucker 19.8, and Whole Milk won its first real game of "
           "the season by 35.66. Then it missed the median by 1.41 and went 1-1. Emmett Johnson: "
           "started for 5.4 last week with Jerry Jeudy's 8.9 on the bench, benched this week for "
           "6.94 while MarShawn Lloyd started for 4.5. That swap alone clears the median. Abhishek "
           "scored 85.48, the league low, 0-13 in all-play, a week after a perfect 164.80. Trevor "
           "Lawrence was on bye, so Abhishek picked up Tanner McKee at 5:39 on Tuesday morning and "
           "J.J. McCarthy at 6:26, and McCarthy scored 10.18. Nico Collins ($43) caught two balls "
           "for six yards. Jaylin Noel, 22.38 last week, scored 1.98 at flex. Isaiah Likely 2.2. "
           "Dameon Pierce (12.78), Kaelon Black (11.76) and Tyrone Tracy (10.32) were all on the "
           "bench. Even the best lineup loses by 12.44.",
        1: "Andrew scored 169.12, the high score of the week, 13-0 in all-play, and won by 51.14, "
           "the biggest margin of the week. He also benched the better quarterback for the second "
           "straight week. Week 6: Dak Prescott started for 13.02, Caleb Williams 16.5 on the "
           "bench. Week 7: Caleb started for 22.12, Dak 23.28 on the bench. Kyle Pitts scored 10.7 "
           "on the bench, his third straight week there: 12.7, 20.5, 10.7. On Saturday Andrew "
           "added Antonio Williams at 9:28, Makai Lemon at 12:26 and Antonio Williams again at "
           "6:24. Antonio Williams plays for Washington, who were on bye. Lemon was gone by "
           "Monday morning and scored 16.2 that night on Nishil's bench. Jon started Bo Nix over "
           "Deshaun Watson, 26.18 to 19.22, the right quarterback two weeks running, and lost by "
           "51.14. Dontayvion Wicks started at flex for 0.00. A.J. Brown ($45) scored 6.3 and has "
           "14.6 points in seven weeks. 3-11, three straight losses, last in the power rankings.",
    },

    "sections": {
        "awards": "Fourteen citations. Three more perfect lineups, and two of them played each "
                  "other.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench.",
        "median": "Week 7's line was 122.55. Barrett made it by 1.41. Anuj missed it by 1.41, in "
                  "the week he finally won a game. Will lost his game by 4.12 and got a win here "
                  "anyway; Anuj won his and lost here. Maclane and Jon missed it by 4.47 and 4.57, one Bo Nix rushing yard apart. "
                  "Right of the line is a win.",
        "standings": "Week 7 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you. Three teams "
                     "hit 100.0 percent and went 2-0, 2-0 and 1-1.",
        "bench": "125.46 points of lineup regret this week, down from 126.46. One point of "
                 "progress, league-wide, in a week. Nishil and Abhishek account for 51.32 of it.",
        "faab": "Every dollar of Week 7, audited. $81 spent, 41 adds. Will spent $40 of it on a "
                "receiver he benched for 3.8. Nishil spent $16 on one who scored 21.0. Andrew "
                "added a Commanders receiver during the Commanders' bye. Twice.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. A.J. Brown: $45, 14.6 points in seven weeks.",
        "studs": "The best and worst starts of Week 7, measured against what Yahoo thought they "
                 "would do. Nico Collins cost $43 and caught two balls for six yards.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        10: "14-0, seven straight. Started Jake Ferguson for 0.00 the day after picking up a tight "
            "end, and still cleared the median. $95 of FAAB, now a museum piece.",
        2: "13-1, 7-0 against the median, cleared it by 1.41 this week. Best-lineup record 14-0. "
           "Barrett no longer needs to be good, just slightly above the middle.",
        1: "169.12, 13-0 in all-play, up five. Benched the wrong quarterback again, the other one "
           "this time. Added a receiver on his own bye week. Twice.",
        4: "Perfect lineup, beat another perfect lineup by 4.12. 11-3 and the best luck in the "
           "league. Up three.",
        5: "96.08, 1-12 in all-play, five-game streak over. Derrick Henry ($45): 5.4. Down two. "
           "First week all year the house had to pay out.",
        6: "98.7 percent, 0-2. Started Keenan Allen the one week he scored 5.6. Third-most points, "
           "6-8, worst luck in the league.",
        8: "118.08, tied with Jon to the hundredth until Yahoo docked Bo Nix a rushing yard. 0-2, streak over. Started a Friday "
           "kicker for 3.0.",
        11: "Third straight perfect lineup, 137.06, 12-1 in all-play. Skattebo from 0.00 to 19.6. "
            "Up two.",
        14: "Benched a 16.48 quarterback he picked up Saturday, started Purdy's two picks. Adonai "
            "Mitchell at flex: 0.00. Four straight losses, 37 moves.",
        12: "85.48, league low, 0-13, lost to the 1-11 team. Down five. The man who runs this "
            "website has stopped calling it a run.",
        3: "Perfect lineup, right quarterback, correct $40 benching. Lost by 4.12. Five straight "
           "head-to-head losses. Will is finally on time and it does not help.",
        9: "First head-to-head win of the season, by 35.66. Missed the median by 1.41, so 1-1. "
           "Benched Emmett Johnson the week he outscored his starter. 2-12.",
        7: "2-0, first median win all year, IDP slot occupied. Also 28.10 points on the bench, "
           "most in the league. 3-11, 36 moves.",
        13: "Right quarterback two weeks running, lost by 51.14. Tied Maclane at 118.08 until a stat "
            "correction took a rushing yard off Bo Nix. 3-11, last.",
    },

    "awards": [
        {"title": "Perfect Beats Perfect",
         "winner": "Kim Jong Nate",
         "line": "100.0 percent against Will's 100.0 percent. Kirk Cousins, a Thursday free agent, "
                 "20.4. Won by 4.12. Last week his perfect lineup scored 81.54. This one counted."},
        {"title": "Perfect, And Still Lost",
         "winner": "Good Will Hunting",
         "line": "Burrow 28.88 started, Stafford 18.5 benched, the $40 receiver benched for 3.8. "
                 "Every call right. Lost by 4.12. Saved by the median."},
        {"title": "Perfect, Three Straight",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Third 100.0 percent week in a row. Cam Skattebo went from 0.00 to 19.6. Best-lineup "
                 "record 11-3, real record 6-8."},
        {"title": "First Blood",
         "winner": "Whole Milk 🥛",
         "line": "0-6 head to head, then a 35.66-point win. Then missed the median by 1.41. Seven "
                 "weeks, one real win, and the median took half of it back."},
        {"title": "Lost To The Milk",
         "winner": "ShakeNBake",
         "line": "85.48, league low, 0-13 in all-play. Two quarterbacks added 47 minutes apart on "
                 "Tuesday morning; J.J. McCarthy scored 10.18. 34.86 points of running backs on "
                 "the bench."},
        {"title": "Wrong Quarterback, Both Directions",
         "winner": "Hail Mary",
         "line": "Week 6: Dak started, Caleb benched, wrong. Week 7: Caleb started, Dak benched for "
                 "23.28, wrong by 1.16. Won by 51.14 anyway."},
        {"title": "Monday Morning Receiver",
         "winner": "FreeGucci",
         "line": "Makai Lemon, added at 7:50 on Monday morning, benched, 16.2 that night. Caleb "
                 "Douglas 20.0 on the bench. 28.10 points of regret. Still 2-0."},
        {"title": "Tied To The Hundredth",
         "winner": "Mac Daddy",
         "line": "118.08. Jon scored 118.08 too, until Yahoo took a rushing yard off Bo Nix. Both 0-2. Eddy Pineiro, "
                 "a Friday pickup, kicked for 3.0."},
        {"title": "Right Quarterback, Lost By Fifty-One",
         "winner": "Fwamming Gwaggon",
         "line": "Bo Nix 26.18 over Deshaun Watson 19.22, correct two weeks running. Dontayvion Wicks "
                 "at flex: 0.00. Lost by 51.14. Last in the power rankings."},
        {"title": "Fourteen And Oh",
         "winner": "Leo the Cleo",
         "line": "Started Jake Ferguson at tight end for 0.00 with a Saturday pickup on the bench. "
                 "Tony Pollard, 36.00 at flex. Nothing he does is punished."},
        {"title": "Closest Call, Still A Win",
         "winner": "A dad",
         "line": "Cleared the median by 1.41, the smallest margin of the week. 7-0 against it. Even "
                 "Barrett's close calls go his way."},
        {"title": "The Keenan Allen Experience",
         "winner": "Bend The Knee 🐲🔥",
         "line": "On the bench: 7.0, 12.2. In the lineup: 5.6. 98.7 percent efficient, 0-2, worst "
                 "luck in the league at -2.00."},
        {"title": "Brissett, Benched",
         "winner": "The Injured Reserved",
         "line": "Added Jacoby Brissett at 3:58 on Saturday, benched his 16.48 for Purdy's two "
                 "picks. Adonai Mitchell at flex: 0.00. Best lineup wins by 11.02."},
        {"title": "The House Paid Out",
         "winner": "The Asshouse Always Wins",
         "line": "96.08, 1-12 in all-play, missed the median by 26.47. Derrick Henry ($45), 5.4. "
                 "First 0-2 of the season."},
    ],

    "waiver_note": (
        "Week 8 waivers process Tuesday night. Chris has $95 and a 14-0 record. Will has $10 "
        "left after a $40 bench piece. Nathan has $7. None of this is advice. Andrew, check the "
        "bye weeks before you add a receiver. Twice."
    ),
}

WEEK8 = {
    "headline": "Maclane Started A Quarterback Who Was Ruled Out. His $2 Bench Back Scored 34.6.",
    "video": {
        "src": "video/2026-wk08.mp4",
        "poster": "video/2026-wk08.jpg",
        "seconds": 42,
        "title": "Week 8 in 42 seconds",
        "blurb": "All fourteen teams, a 16-0 that will not end, a quarterback who never left the "
                 "sideline, a two-cent defense swap and the best start of the season. Sound on.",
    },
    "kicker": "(Lamar Jackson: 0.00. Aaron Rodgers on the bench. 67.9 percent, the worst lineup of the "
              "season. The best one scores 158.68.)",
    "lede": (
        "Maclane started Lamar Jackson, who was ruled out, and got 0.00 from the quarterback slot "
        "with Aaron Rodgers on the bench. Tyler Allgeier, a $2 auction buy, ran for 147 yards and "
        "two touchdowns on that bench: 34.6. Kenny Gainwell added 16.0 next to him. On Sunday "
        "morning Maclane picked up the Lions, started them for 10.42 and benched the Vikings, who "
        "scored 10.44. 50.90 points of regret, 67.9 percent, the worst lineup anyone has played "
        "this season. His best lineup was the second-highest score of the week. He went 0-2. "
        "Elsewhere: Chris is 16-0. Barrett scored 160.90 and beat everybody. Joe Burrow scored "
        "44.48 for Will, the best start of the season, and snapped a five-game losing streak. "
        "Jon played his first perfect lineup of the year and went 0-2 with it. Anuj is on a "
        "winning streak."
    ),

    "games": {
        9: "Anuj won again. Two straight after 0-6, and his first 2-0 week of the season: he cleared "
           "the median by 1.54, the smallest margin on the right side of the line. Dak Prescott "
           "scored 19.8, Bucky Irving 23.0. Then the Emmett Johnson file, now three entries long. "
           "Week 6: started, 5.4. Week 7: benched, 6.94. Week 8: benched, 128 receiving yards, "
           "26.06. Anuj's regret this week was 26.06 points, all of it Emmett. Tre Tucker started "
           "at receiver and scored 0.00. Jon played his first perfect lineup of the season, 100.0 "
           "percent, 109.52, and it was the eighth score in the league: missed the median by 1.54, "
           "lost by 3.08, 0-2. Bo Nix over Deshaun Watson, 19.28 to 11.16, the right quarterback "
           "three weeks running. Bijan Robinson ($69) scored 7.6, Chris Godwin 0.00. A.J. Brown was "
           "on bye: 14.6 points in eight weeks for $45, $3.08 a point, exactly the margin Jon lost "
           "by. 3-13, four straight.",
        7: "Nishil won his second straight head-to-head game and still went 1-1, the only team the "
           "median sunk this week, by 4.48. Omar Cooper ($16), 21.0 last week, started and scored "
           "0.00. Makai Lemon, benched last Monday the night he scored 16.2, started this week and "
           "scored 8.7. Jaydon Blue, a Wednesday pickup, scored 8.16 on the bench. Alex Singleton "
           "held the IDP slot again, 13.0. Abhishek played a perfect lineup, 100.0 percent, 96.80. "
           "It was perfect because five of his bench players were on bye: Nico Collins, Isaiah "
           "Likely, Tank Dell, Mike Evans and Ka'imi Fairbairn, zero each. He made six adds and "
           "started all six: Chig Okonkwo ($0) 2.2, Chad Ryland ($0) 10.9, the Falcons 6.7, Savion "
           "Williams 2.8, Elic Ayomanor 4.9 and Treylon Burks, added at 1:19 on Sunday, 9.6. 37.1 "
           "points from six transactions. Last week he lost to the 1-11 team. This week he lost to "
           "the 3-11 team. 2-11 in all-play.",
        6: "Darrius spent $10 on Tuesday night and both bids started. Malik Willis ($5) scored 15.64 "
           "at quarterback. The Jaguars ($5) scored a touchdown and 21.98. Tyler Goodson, a Friday "
           "pickup, scored 9.46 and Michael Wilson ($8) 23.8. Then the Keenan Allen Experience, "
           "season two: benched for 7.0, benched for 12.2, started for 5.6, benched this week for "
           "10.2. Parker Washington scored 3.1 in the flex spot Keenan would have had. 2-0 anyway, "
           "up three to third, at 8-8. Greg (IR) had Brock Purdy on bye, so he started Jacoby "
           "Brissett, the quarterback he benched for 16.48 last week. Brissett threw for 119 yards "
           "and an interception: 4.46 on a 19.11 projection. Zay Flowers started and scored 0.00. "
           "Bhayshul Tuten scored 29.9 and Jonah Coleman 18.4, and the median saved Greg by 21.46, "
           "so 1-1. Five straight head-to-head losses. Dylan Sampson scored 11.86 on the bench. "
           "38 moves.",
        1: "Andrew finally started Kyle Pitts. Pitts had scored 12.7, 20.5 and 10.7 on the bench in "
           "his last three weeks. In the lineup: two catches, six yards, 1.6. Harold Fannin scored "
           "20.4 on the bench behind him. Chris Rodriguez, a $2 waiver claim, scored 12.3 on the "
           "bench too. On Saturday afternoon Andrew added Ja'Kobi Lane at 12:40, Justice Hill at "
           "1:34 and Corey Kiner at 5:13. Lane was gone before kickoff; Hill (5.5) and Kiner (3.8) "
           "watched from the bench. Antonio Williams, the receiver he added twice during Washington's "
           "bye, started this week and scored 7.9. 81.7 percent, won by 20.90, 2-0. Maclane started "
           "Lamar Jackson, who was ruled out: 0.00, with Aaron Rodgers on the bench. Tyler Allgeier "
           "($2) scored 34.6 on the bench and Kenny Gainwell 16.0, while Jonathan Taylor ($62) "
           "started for 4.7 and Keon Coleman for 0.9 at flex. Lions picked up Sunday at 8:09 AM and "
           "started for 10.42; Vikings benched for 10.44. Tee Higgins scored 34.5 and it was not "
           "close. 67.9 percent, the worst lineup of the season. The best one scores 158.68, "
           "beats Andrew by 30 and clears the median by 47.62. Maclane missed it by 3.28.",
        3: "Joe Burrow threw for 462 yards and five touchdowns and ran for another: 44.48, the best "
           "start by anyone this season. Ja'Marr Chase added 27.6. Matthew Stafford scored 9.28 on "
           "the bench, the right quarterback for the second week running. 155.46, 12-1 in all-play, "
           "won by 47.34. Will's five-game head-to-head losing streak is over. The Jets defense "
           "scored 2.76, after 3.7 last week, and is still starting. Greg (Miley) had three straight "
           "perfect lineups. This week: Jared Goff started for 10.04, Bryce Young scored 12.36 on "
           "the bench, 95.3 percent, streak over. Javonte Williams, 155 rushing yards last week, ran "
           "for 56: 6.2. Cam Skattebo was on bye. Missed the median by 2.94, 0-2, down two.",
        10: "16-0. Eight head-to-head wins, eight median wins, and Chris played his first perfect "
            "lineup of the season to make sure. He started four players he added this week: the "
            "Commanders (15.42) and Foyesade Oluokun (9.0), both added Wednesday at 11:26, Marvin "
            "Mims (7.7), added Thursday night, and Greg Dulcich, added at 1:43 on Sunday afternoon, "
            "6.3 at tight end. Tony Pollard scored 28.2, Josh Allen 27.56, Jahmyr Gibbs 25.8. $95 of "
            "FAAB left, $5 spent all season. Tom scored 93.10, the league low, 0-13 in all-play. Last week he "
            "started Kyler Murray over Patrick Mahomes and was right by 6.90. This week, same call: "
            "Kyler 20.9, Mahomes 25.44 on the bench. Brenton Strange cost $12, the biggest bid of "
            "the week, and scored 6.5 at flex. AJ Barner, added at 1:08 on Sunday, scored 3.3 at "
            "the other flex. Drake London ($45): 3.3. Lost by 53.48. The house is 0-2 for the "
            "second straight week.",
        2: "Barrett scored 160.90, the high score of the week, 13-0 in all-play, and played his first "
           "perfect lineup of the season. Brock Bowers caught two touchdowns, 24.7. Braelon Allen "
           "($1) scored 23.3. Jordan Love ($2) threw three, 22.52, and has 155.84 points this "
           "season, the best value in the league. 8-0 against the median, best-lineup record 16-0, "
           "won by 64.72, the biggest margin of the week. Nathan benched Kirk Cousins for Jayden "
           "Daniels, back from his bye. Cousins: three touchdown passes and a rushing touchdown, "
           "28.18, on the bench. Daniels: 14.98. CeeDee Lamb scored 9.3, Quinshon Judkins 5.9. 96.18, "
           "1-12 in all-play, 0-2. Yahoo also went back and gave Fred Warner a tackle and a forced "
           "fumble from Week 7, so Nathan's perfect lineup that week now wins by 4.12. Nice for "
           "him. This week it does not help.",
    },

    "sections": {
        "awards": "Fourteen citations. One quarterback who never played, one who threw five "
                  "touchdowns, and a defense swap decided by two cents.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench.",
        "median": "Week 8's line was 111.06, the lowest of the season. Anuj cleared it by 1.54. Jon "
                  "missed it by 1.54 with a perfect lineup. Greg (IR) lost his game and got a win "
                  "here; Nishil won his and lost here. Right of the line is a win.",
        "standings": "Week 8 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you. Four teams "
                     "hit 100.0 percent. Two went 2-0, two went 0-2.",
        "bench": "158.90 points of lineup regret this week, up from 125.46. Maclane accounts for "
                 "50.90 of it by himself, starting with a quarterback who was ruled out.",
        "faab": "Every dollar of Week 8, audited. $29 spent, 33 adds, the quietest week since "
                "Week 1. Darrius spent $10 and got 37.62 points. Tom spent $12 on a tight end "
                "who scored 6.5.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. A.J. Brown: $45, 14.6 points in eight weeks.",
        "studs": "The best and worst starts of Week 8, measured against what Yahoo thought they "
                 "would do. Lamar Jackson is not on this list because Yahoo projected him for zero. "
                 "Maclane did not.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        10: "16-0, eight straight, first perfect lineup of the year. Started a tight end he picked "
            "up at 1:43 on Sunday. $95 of FAAB, still in the wrapper.",
        2: "160.90, 13-0 in all-play, first perfect lineup, won by 64.72. 8-0 against the median. "
           "Jordan Love cost $2.",
        6: "Two $5 bids, 37.62 points, up three to third at 8-8. Benched Keenan Allen the week he "
           "scored 10.2. Of course.",
        1: "Started Kyle Pitts after three weeks on the bench: 1.6. Fannin 20.4 on the bench. Won "
           "by 20.90 anyway. Down one.",
        5: "93.10, league low, 0-13 in all-play. Kyler over Mahomes, wrong by 4.54. $12 for a 6.5 "
           "tight end. Second straight 0-2.",
        4: "Benched Kirk Cousins for 28.18, lost by 64.72. 1-12 in all-play. Down two. Last week's "
           "win got bigger after the fact.",
        14: "Started Brissett the week after benching him: 4.46. Saved by the median by 21.46. Five "
            "straight losses, 38 moves. Up two.",
        3: "Burrow 44.48, best start of the season. Right quarterback again. Losing streak over at "
           "five, up three.",
        8: "Started Lamar Jackson, ruled out, 0.00. Allgeier 34.6 on the bench. 67.9 percent, worst "
           "lineup of the season. Down two.",
        11: "Perfect streak over at three. Goff 10.04 started, Bryce Young 12.36 benched. 0-2, down "
            "two.",
        12: "Perfect lineup, 96.80, because five bench players were on bye. Lost to the 3-11 team a "
            "week after losing to the 1-11 team.",
        9: "2-0, two straight wins. Benched Emmett Johnson for 26.06, the third straight wrong call "
           "on him. Still won.",
        7: "Second straight head-to-head win, sunk by the median by 4.48. Omar Cooper ($16): 0.00. "
           "38 moves.",
        13: "First perfect lineup of the season: 109.52, 0-2. Lost by 3.08. A.J. Brown costs $3.08 "
            "a point. Last.",
    },

    "awards": [
        {"title": "Started A Man Who Was Ruled Out",
         "winner": "Mac Daddy",
         "line": "Lamar Jackson, 0.00. Aaron Rodgers on the bench. Tyler Allgeier ($2), 34.6 on the "
                 "bench. 67.9 percent, the worst lineup of the season. Best lineup: 158.68."},
        {"title": "Two Cents, Again",
         "winner": "Mac Daddy",
         "line": "Picked up the Lions at 8:09 on Sunday morning, started them for 10.42. Benched "
                 "the Vikings: 10.44."},
        {"title": "Sixteen And Oh",
         "winner": "Leo the Cleo",
         "line": "First perfect lineup of the season, with a tight end added at 1:43 on Sunday. "
                 "Eight and oh head to head, eight and oh against the median."},
        {"title": "Beat Everybody",
         "winner": "A dad",
         "line": "160.90, 13-0 in all-play, perfect lineup, won by 64.72. Jordan Love, $2 in the "
                 "auction, has 155.84 points."},
        {"title": "Five Touchdowns, Finally A Win",
         "winner": "Good Will Hunting",
         "line": "Joe Burrow, 462 yards, five passing touchdowns, one rushing: 44.48, the best "
                 "start of the season. Five-game losing streak over."},
        {"title": "Perfect, And Still 0-2",
         "winner": "Fwamming Gwaggon",
         "line": "First 100.0 percent week of the year. 109.52, the eighth score. Missed the median "
                 "by 1.54, lost by 3.08."},
        {"title": "The Emmett Johnson File",
         "winner": "Whole Milk 🥛",
         "line": "Started for 5.4, benched for 6.94, benched for 26.06. Wrong three weeks running. "
                 "Went 2-0 anyway, two straight wins."},
        {"title": "Finally Started Him, Part II",
         "winner": "Hail Mary",
         "line": "Kyle Pitts on the bench: 12.7, 20.5, 10.7. Kyle Pitts in the lineup: 1.6. Harold "
                 "Fannin scored 20.4 behind him."},
        {"title": "Benched Cousins, Of All Weeks",
         "winner": "Kim Jong Nate",
         "line": "Kirk Cousins, four total touchdowns, 28.18 on the bench. Jayden Daniels, 14.98. "
                 "Lost by 64.72."},
        {"title": "Ten Dollars, Thirty-Seven Points",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Malik Willis ($5) 15.64, Jaguars ($5) 21.98. Benched Keenan Allen for 10.2, the "
                 "week after starting him for 5.6. Up three."},
        {"title": "Brissett, Started",
         "winner": "The Injured Reserved",
         "line": "Benched him for 16.48 last week. Started him this week: 4.46. Zay Flowers 0.00. "
                 "Saved by the median."},
        {"title": "Perfect Because Nobody Else Could Play",
         "winner": "ShakeNBake",
         "line": "100.0 percent with five bench players on bye. Six adds, six starts, 37.1 points. "
                 "Lost to FreeGucci."},
        {"title": "The House Lost Twice Again",
         "winner": "The Asshouse Always Wins",
         "line": "93.10, league low. Mahomes 25.44 on the bench. $12 for Brenton Strange: 6.5. "
                 "Second straight 0-2."},
        {"title": "Won The Game, Lost To A Number",
         "winner": "FreeGucci",
         "line": "Beat ShakeNBake by 9.78, missed the median by 4.48. Omar Cooper ($16), 21.0 last "
                 "week, 0.00 this week."},
    ],

    "waiver_note": (
        "Week 9 waivers process Tuesday night. Chris has $95 and does not need it. Nathan has $7 "
        "and a Kirk Cousins problem. Maclane, check the injury report before kickoff. None of this "
        "is advice."
    ),
}

WEEK9 = {
    "headline": "Sixteen And Oh Is Dead. Chris Scored The Fewest Points In The League.",
    "video": {
        "src": "video/2026-wk09.mp4",
        "poster": "video/2026-wk09.jpg",
        "seconds": 68,
        "title": "Week 9, narrated",
        "blurb": "All fourteen teams, the end of 16-0, every score against the median, the highest score of "
                 "the season and a $20 receiver famous for scoring zero. Now with a narrator. Sound on. "
                 "Music: Funk Game Loop by Kevin MacLeod (incompetech.com), CC BY 4.0.",
    },
    "kicker": "(99.18, 0-13 in all-play. Tyler Shough 19.7 on the bench. Even the best lineup goes 0-2.)",
    "lede": (
        "Chris was 16-0. Eight head-to-head wins, eight median wins, $95 of FAAB he never needed. "
        "In Week 9 he scored 99.18, the lowest score in the league, 0-13 in all-play. Josh Allen "
        "started for 13.86 with Tyler Shough's 19.7 on the bench. Tony Pollard was on bye. Tyler "
        "Higbee, picked up Wednesday morning, scored 1.8 at tight end. His best lineup scores "
        "105.02 and still loses both games. Nathan beat him by 11.72 with Kirk Cousins on the "
        "bench again. Barrett scored 179.28, the highest score of the season, and takes first in "
        "the power rankings. Jon paid $20 for Adonai Mitchell, the league's most reliable zero, "
        "started him, and got the zero. Greg (Miley) benched Bryce Young for 21.34 and started "
        "Jared Goff for 6.30. Darrius finally benched Keenan Allen in the right week."
    ),

    "games": {
        13: "The closest game of the week, 1.34, and the first win in five for Jon. He played his "
            "second straight perfect lineup, and it was perfect for the same reason Abhishek's was "
            "last week: all five bench players scored zero. A.J. Brown, David Montgomery, Jaylen "
            "Warren, Dontayvion Wicks, Deshaun Watson, 0.00 each. On Wednesday Jon paid $20 for "
            "Adonai Mitchell, the receiver Greg (IR) started for 0.00 in Week 7 and this site "
            "called the league's most reliable zero. Jon started him at receiver. 0.00, on a 9.53 "
            "projection. Bijan Robinson ($69) finally showed up for 24.7 and the Packers scored "
            "16.98. 113.16, the eighth score in the league for the second straight week: missed "
            "the median by 0.88 after missing it by 1.54. A.J. Brown: 14.6 points in nine weeks, "
            "$45. Nishil lost by 1.34 and missed the median by 2.22, 0-2. His best lineup was "
            "127.42 and wins both. Jordan Watkins, a Wednesday pickup, scored 16.6 on the bench. "
            "Mack Hollins, added at 12:40 on Sunday, scored 11.1 on the bench. Caleb Douglas 10.0 "
            "on the bench. DJ Moore started at flex for 5.1. Drake Maye threw three touchdowns and "
            "three interceptions. 15.60 points of regret, 40 moves, 4-14.",
        9: "Three straight head-to-head wins for Anuj, after 0-6. 125.88, 2-0, the second sweep in "
           "a row. Bucky Irving scored 26.5 and Jake Bates kicked for 15.4. Anuj spent $21 on Mike "
           "Gesicki, the biggest bid of the week, and started him at flex: two catches, eleven "
           "yards, 2.1. The Emmett Johnson file, entry four. Week 6: started, 5.4. Week 7: "
           "benched, 6.94. Week 8: benched, 26.06. Week 9: benched, a rushing touchdown, 10.56. "
           "Four weeks, four wrong calls, and Anuj has won three of them anyway. Maclane went "
           "from the worst lineup of the season to a perfect one. Lamar Jackson on IR, Aaron "
           "Rodgers on bye, Sam Darnold claimed for $0 on Wednesday and gone by Sunday. "
           "Michael Penix Jr., a Friday pickup, scored 14.48. Carson Schwesinger scored 18.5 "
           "at IDP. Demarcus Robinson, added at 12:38 on Sunday, started for 3.7, and it was still "
           "the best call available. The Vikings are gone; the Lions scored 11.04. 114.92, 100.0 "
           "percent, cleared the median by 0.88, the smallest margin of the week. 1-1. Jonathan "
           "Taylor ($62): 6.9 and a fumble.",
        4: "Nathan ended the streak. Chris was 16-0, Nathan beat him by 11.72, and Nathan still "
           "missed the median by 3.14 and went 1-1, because 110.90 was the tenth score of the "
           "week. CeeDee Lamb caught ten balls for 195 yards, 30.5. Then the Kirk Cousins file, "
           "entry two. Week 8: benched for 28.18, Jayden Daniels started for 14.98. Week 9: "
           "benched for 15.64, Daniels started for 14.56. Wrong both weeks, by 13.20 and then "
           "1.08. Efton Chism scored 13.4 on the bench. Nathan's best lineup goes 2-0. He is 12-6 "
           "with the best luck in the league. Chris: Josh Allen 13.86, Tyler Shough 19.7 on the "
           "bench. Tony Pollard on bye, zero. Jahmyr Gibbs ($73) 13.4 on a 22.71 projection, "
           "Kyren Williams 7.6. Chris picked up Eddy Pineiro, the Bears and Tyler Higbee inside "
           "three minutes on Wednesday morning. Pineiro kicked 8.5, the Bears never played for "
           "him, and Higbee caught one ball for 1.8 at tight end. The Chiefs, added at 11:42 on "
           "Saturday night, scored 14.0. 99.18, the lowest score in the league, 0-13 in all-play, "
           "0-2. The best lineup scores 105.02: still the lowest score in the league. $95 of FAAB, "
           "untouched, now a monument.",
        12: "Abhishek lost to the 1-11 team in Week 7 and the 3-11 team in Week 8. In Week 9 he drew "
            "Greg (IR) and won by 31.48. The 49ers, a $0 waiver claim, intercepted three passes "
            "and scored a touchdown: 21.24. Tank Dell, projected for 3.07, scored 19.54 at flex. "
            "Ka'imi Fairbairn kicked for 17.8. Chig Okonkwo, cut and then re-added on Saturday, "
            "scored 8.7 at the other flex. KaVontae Turpin, added Wednesday, scored zero on the "
            "bench. 133.16, 2-0. Greg (IR) started Josh Jacobs at flex. Yahoo projected Jacobs for "
            "0.00. He ran for five yards: 0.5. Brock Purdy scored 26.28, Tyler Bass ($4) 13.6, and "
            "Terrance Ferguson ($3) went straight to injured reserve. Zay Flowers ($34) 4.8, Tucker "
            "Kraft 1.4. 101.68, 0-2. Greg's best lineup also goes 0-2. Six straight head-to-head "
            "losses, 40 moves, down four to eleventh.",
        2: "179.28. The highest score of the season, 13-0 in all-play, and Barrett is now 17-1, "
           "9-0 against the median, with a best-lineup record of 18-0. Jordan Love ($2) threw for "
           "372 yards and three touchdowns and ran for another: 36.18. Love has 192.02 points "
           "this season, for two dollars. Kenneth Walker ($43) scored three touchdowns, 35.3. "
           "Matthew Golden ($5) caught ten balls for 164 yards, 29.4. Ladd McConkey ($28) started "
           "and did not record a stat: 0.00. It did not matter at all. Will scored 140.42, the "
           "fourth-highest score of the week, 10-3 in all-play, and lost by 38.86. Joe Burrow "
           "scored 29.54 and Ja'Marr Chase 28.5. Then the bench: DeMario Douglas ($40) 13.7, "
           "Denzel Boston 12.8, Seth McGowan 10.7, while Malik Washington (3.1) and Josh Downs "
           "(3.9) started. 19.50 points of regret. The Jets defense scored 9.04 and is still "
           "starting. The median saved Will by 26.38. 6-12, the worst luck in the league at "
           "-2.15, and a best-lineup record of 11-7.",
        6: "C.J. Stroud, a $1 auction quarterback, threw five touchdowns for 384 yards: 36.36, the "
           "best start of the week. James Cook scored 17.7, Travis Kelce 15.3 and the Jaguars "
           "13.16. Cairo Santos, added Wednesday, kicked for 9.3 and Jordyn Brooks, added at 11:50 "
           "on Sunday, 8.0 at IDP. 99.1 percent, 143.96, 2-0. And the Keenan Allen Experience "
           "reaches its final form: benched, 5.6. The exact number he scored the one week Darrius "
           "started him. For once the bench was the right place. Jaxon Smith-Njigba ($63) scored "
           "8.6 on a 21.08 projection. Tom lost by 44.28, scored 99.68, 1-12 in all-play, and went "
           "0-2 for the third straight week. He spent $15 on Tuesday night: Kaelon Black ($12) "
           "scored 8.24 on the bench and the Texans ($3) 16.72 in the lineup. Romeo Doubs and "
           "Tyjae Spears were claimed for $0 and went straight to injured reserve. Derrick Henry "
           "($45) ran for 57 yards and threw for minus three: 5.58. Aaron Jones 2.6 at flex. "
           "Brenton Strange 3.2. Six straight losses counting the median. The house is closed.",
        1: "Andrew won by 48.40, the biggest margin of the week. Puka Nacua caught 14 balls, 31.0. "
           "Christian Watson scored 28.6 and Luther Burden 18.2. The Steelers were on bye, so on "
           "Sunday morning Andrew cut Alec Pierce and picked up the Giants: 14.5. Then the Kyle "
           "Pitts file. On the bench: 12.7, 20.5, 10.7. In the lineup: 1.6, and this week 3.8 at "
           "flex, with Chris Rodriguez scoring 10.2 on the bench. Justice Hill, added two weeks "
           "ago and benched for 5.5, scored 19.5 on the bench, while D'Andre Swift ($26) started "
           "and ran for 31 yards, 3.1, the worst start of the week against his projection. Devin "
           "Singletary ($8) started at the other back spot: 4.9. 22.80 points of regret and 2-0 "
           "anyway. Three straight wins. Greg (Miley) started Jared Goff for 6.30 with Bryce Young "
           "on the bench: three touchdowns, 21.34. Week 8: Goff 10.04 started, Young 12.36 "
           "benched. Wrong two weeks running, by 15.04 this time. Nick Bolton scored 10.5 on the "
           "bench while Travis Hunter scored 2.9 at IDP. Harrison Butker, a Thursday pickup, "
           "kicked for 5.0. Jaylen Waddle ($24) 2.7. 80.0 percent, the worst lineup of the week. "
           "0-2, down two.",
    },

    "sections": {
        "awards": "Fourteen citations. One undefeated season ended, one season high, and a $20 bid "
                  "on a receiver whose whole reputation is zero.",
        "power": "Season to date: record, points, all-play and this week's form, weighted, with "
                 "movement from last week. Best lineup is the record each team would own if it "
                 "had started its best legal lineup every week, everyone else exactly as they "
                 "played. The tax is the difference: wins left on your own bench. Barrett is "
                 "first for the first time all season, after seven straight weeks of Chris.",
        "median": "Week 9's line was 114.04. Maclane cleared it by 0.88 with a perfect lineup. Jon "
                  "missed it by 0.88 with a perfect lineup. Will and Maclane lost their games and "
                  "got a win here; Nathan and Jon won theirs and lost here. Chris missed it by "
                  "14.86, his first loss to the median all season. Right of the line is a win.",
        "standings": "Week 9 scoring, both results, and how much of your own roster you managed "
                     "to start. Efficiency is what you scored over what your best legal lineup "
                     "would have scored. Injured reserve does not count against you. Two teams "
                     "hit 100.0 percent, Maclane and Jon, and they finished 0.88 either side of "
                     "the median.",
        "bench": "147.58 points of lineup regret this week, down from 158.90. Greg (Miley) leads "
                 "with 26.14, most of it a 21.34 quarterback on the bench.",
        "faab": "Every dollar of Week 9, audited. $71 spent, 32 adds. The two biggest bids, $21 "
                "and $20, both started and scored 2.1 points between them.",
        "money": "Auction dollars against everything each player has scored so far, started or "
                 "not. Jordan Love: $2, 192.02 points. A.J. Brown: $45, 14.6.",
        "studs": "The best and worst starts of Week 9, measured against what Yahoo thought they "
                 "would do. Two quarterbacks who cost three dollars between them scored 72.54.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        2: "179.28, the highest score of the season. 17-1, 9-0 against the median, best-lineup "
           "18-0. Jordan Love ($2): 36.18. Up one to first.",
        10: "16-0 is over. 99.18, league low, 0-13 in all-play, Shough 19.7 on the bench. Best "
            "lineup still 0-2. $95 of FAAB, still unopened.",
        1: "Won by 48.40, three straight. Started Pitts again: 3.8. Justice Hill 19.5 on the "
           "bench. Up one.",
        6: "Stroud ($1) threw five touchdowns. Benched Keenan Allen for 5.6, finally correct. 99.1 "
           "percent, 2-0. Down one anyway.",
        4: "Ended Chris's streak with Kirk Cousins on the bench again. Missed the median by 3.14. "
           "Best luck in the league. Up one.",
        5: "99.68, third straight 0-2. Derrick Henry threw for minus three yards. $12 for a bench "
           "back. Down one.",
        8: "Worst lineup of the season to a perfect one in seven days. Saved by the median by "
           "0.88. Up two.",
        3: "140.42, fourth-best score, lost by 38.86 to the season high. 19.50 on the bench. Worst "
           "luck in the league.",
        12: "49ers ($0) 21.24, Tank Dell 19.54, won by 31.48. Finally beat a team with a worse "
            "record. Up two.",
        9: "Three straight wins after 0-6. Benched Emmett Johnson for 10.56, wrong four weeks "
           "running. $21 for 2.1 points of Gesicki. Up two.",
        14: "Started Josh Jacobs, projected 0.00: 0.5. Six straight losses, 40 moves. Down four.",
        11: "Benched Bryce Young for 21.34, started Goff for 6.30. Wrong quarterback two weeks "
            "running. 80.0 percent. Down two.",
        7: "Lost by 1.34, missed the median by 2.22. Benched 27.7 points of receivers added this "
           "week. 0-2, 40 moves.",
        13: "Paid $20 for the league's most reliable zero and got 0.00. Second straight perfect "
            "lineup, second straight eighth score. First win in five.",
    },

    "awards": [
        {"title": "Sixteen And Done",
         "winner": "Leo the Cleo",
         "line": "16-0 to 16-2 in one week. 99.18, league low, 0-13 in all-play. Shough 19.7 on the "
                 "bench. The best lineup also goes 0-2."},
        {"title": "Season High",
         "winner": "A dad",
         "line": "179.28, the highest score of 2026. Jordan Love ($2) 36.18, Kenneth Walker 35.3. "
                 "Ladd McConkey started for 0.00 and nobody noticed."},
        {"title": "Giant Killer, Median Victim",
         "winner": "Kim Jong Nate",
         "line": "Beat the 16-0 team by 11.72. Missed the median by 3.14. Benched Kirk Cousins for "
                 "15.64, wrong two weeks running."},
        {"title": "Paid For The Zero",
         "winner": "Fwamming Gwaggon",
         "line": "$20 for Adonai Mitchell, the league's most reliable zero. Started him. 0.00. Perfect "
                 "lineup anyway, because the whole bench scored zero too."},
        {"title": "Wrong Quarterback, Again",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Goff 6.30 started, Bryce Young 21.34 benched. Last week: Goff 10.04, Young 12.36. "
                 "80.0 percent, worst lineup of the week."},
        {"title": "One Dollar, Five Touchdowns",
         "winner": "Bend The Knee 🐲🔥",
         "line": "C.J. Stroud, $1, 384 yards, five touchdowns, 36.36. Benched Keenan Allen for 5.6, "
                 "the right call at last."},
        {"title": "Worst To Perfect",
         "winner": "Mac Daddy",
         "line": "67.9 percent last week, 100.0 this week. Michael Penix Jr., a Friday pickup, "
                 "14.48. Saved by the median by 0.88."},
        {"title": "The Emmett Johnson File, Vol. 4",
         "winner": "Whole Milk 🥛",
         "line": "Benched again, a touchdown, 10.56. Started a $21 Mike Gesicki for 2.1 instead. Won "
                 "anyway, three straight."},
        {"title": "The Kyle Pitts File, Vol. 2",
         "winner": "Hail Mary",
         "line": "Started him again: 3.8. Justice Hill 19.5 on the bench, D'Andre Swift 3.1 in the "
                 "lineup. Won by 48.40 anyway."},
        {"title": "Lost To The Season High",
         "winner": "Good Will Hunting",
         "line": "140.42, 10-3 in all-play, lost by 38.86. DeMario Douglas ($40) 13.7 on the bench. "
                 "Worst luck in the league."},
        {"title": "Beat Someone Worse",
         "winner": "ShakeNBake",
         "line": "After losses to the 1-11 and 3-11 teams, a 31.48-point win. 49ers ($0) 21.24, "
                 "Tank Dell 19.54 on a 3.07 projection."},
        {"title": "Started A Projected Zero",
         "winner": "The Injured Reserved",
         "line": "Josh Jacobs at flex, projected 0.00, scored 0.5. Six straight head-to-head losses. "
                 "Even the best lineup goes 0-2."},
        {"title": "Two Receivers, Both Benched",
         "winner": "FreeGucci",
         "line": "Jordan Watkins (Wednesday) 16.6 and Mack Hollins (Sunday) 11.1, both on the bench. "
                 "Lost by 1.34. Best lineup goes 2-0."},
        {"title": "The House Is Closed",
         "winner": "The Asshouse Always Wins",
         "line": "Third straight 0-2. Derrick Henry ($45): 57 rushing yards, minus three passing, "
                 "5.58. $12 Kaelon Black, benched."},
    ],

    # Unlocked & Loaded, the weekly newsletter (newsletter.html). Team cards come from the
    # blurbs and awards above; this is only what the newsletter adds on top.
    "newsletter": {
        "intro": "Chris lost. Both games. To Nathan and to a number. Barrett scored the most points "
                 "anyone has scored all year and now sits alone in first. Find your team below; "
                 "everyone got one.",
        "next": [
            [2, 10, "17-1 against 16-2. First place against the guy who owned it for seven weeks. "
                    "Chris has $95 of FAAB and one week to remember how to use it."],
            [4, 6, "The luckiest team in the league against the unluckiest. Nathan, start Kirk Cousins "
                   "or explain yourself."],
            [1, 3, "Andrew's three-game streak against Will's worst luck in the league. Somebody's "
                   "bench is about to outscore somebody's lineup."],
            [12, 5, "Abhishek finally beat a worse team. Tom has lost six straight counting the "
                    "median. One of these runs ends Sunday."],
            [7, 8, "Nishil benched 27.7 points of fresh receivers. Maclane went from 67.9 percent to "
                   "perfect. Start the guys you pick up, both of you."],
            [9, 11, "Anuj has won three straight while benching Emmett Johnson. Greg has started the "
                    "wrong quarterback two weeks running. Something has to give."],
            [13, 14, "4-14 against six straight losses. Jon has $8 left after paying $20 for a zero. "
                     "Greg has 40 moves. The loser owns the basement."],
        ],
    },

    "waiver_note": (
        "Week 10 waivers process Tuesday night. Chris has $95 and, for the first time, a reason. "
        "Jon has $8 after $20 on a zero. Nathan has $7 and still has Kirk Cousins on his bench. "
        "None of this is advice."
    ),
}

WEEK10 = {
    "headline": "Andrew Made Sixteen Adds In One Week. Two Were Broncos. The Broncos Were On Bye.",
    "video": {
        "src": "video/2026-wk10.mp4",
        "poster": "video/2026-wk10.jpg",
        "seconds": 79,
        "title": "Week 10, narrated",
        "blurb": "All fourteen teams, sixteen adds for 110.56, two leaders tied at 18-2, the median split by "
                 "0.95 both ways, and a season high left on a bench. Sound on. "
                 "Music: Funk Game Loop by Kevin MacLeod (incompetech.com), CC BY 4.0.",
    },
    "kicker": "(110.56, a perfect lineup, 1-12 in all-play. Lost by 63.84, the biggest blowout of the week.)",
    "tldr": [
        ["🛒", "Andrew made 16 adds. Two were Broncos. Denver was on bye. He lost by 63.84."],
        ["🪑", "Will scored 174.40 and still left a 194.64 lineup on his bench, 15.36 above the season high."],
        ["👑", "Chris beat Barrett. Both are 18-2."],
        ["📁", "Anuj finally started Emmett Johnson: 33.1. Lost by 3.42."],
        ["⚖️", "The median split 0.95 both ways. Last week it was 0.88."],
    ],
    "lede": (
        "Andrew added sixteen players in Week 10. At 9:18 on Sunday morning he cut CJ Daniels, added "
        "the day before, for J.K. Dobbins. At 1:00 he cut Reggie Virgil, a $1 waiver claim, for Pat "
        "Bryant. Dobbins and Bryant both play for Denver. Denver was on bye. Six of his starters were "
        "added this week and the lineup was perfect: 110.56, 1-12 in all-play, and a 63.84-point loss "
        "to Will, who scored 174.40 and left a 194.64 lineup on the table, 15.36 more than the season "
        "high. Chris beat Barrett by 16.96, so the top two are both 18-2. Barrett cleared the median "
        "by 0.95 and Nathan missed it by 0.95, a week after it split 0.88 both ways. Chris opened the "
        "$95 monument and spent $6. Anuj started Emmett Johnson, finally, for 33.1, and lost by 3.42."
    ),

    "games": {
        11: "The closest game of the week, 3.42. Anuj finally did it. The Emmett Johnson file, entry "
            "five: started, 101 rushing yards, 70 receiving, two touchdowns, 33.1. Four wrong weeks and "
            "then the right one, and it lost. Dak Prescott threw five touchdowns for 35.42. Then the "
            "rest. Corey Kiner, $30, the biggest bid of the week, started for 6.14. Audric Estime, $10, "
            "3.6 on the bench. $40 of FAAB for 9.74 points. Three tight ends started: Sam LaPorta 2.1, "
            "Hunter Henry 3.2 and Mike Gesicki 1.4 at flex. Gesicki cost $21 last week and has 3.5 "
            "points in two starts. Nate Landman, a Saturday pickup, 1.0 at IDP. 113.40, 0-2, 2-11 in "
            "all-play, and the three-game streak is over. Greg (Miley) started Jared Goff over Bryce "
            "Young, the right quarterback for the first time in three weeks: 22.42 to 8.1. Cam "
            "Skattebo scored 25.7 and Travis Hunter 10.9 at IDP, with Nick Bolton (9.0) correctly on "
            "the bench. A perfect lineup, 100.0 percent. It scored 116.82, missed the median by 7.75, "
            "and went 1-1. Sunk by the median, the only team that was.",
        10: "First place against first place, and Chris took it back. Jahmyr Gibbs ($73) ran for 153 "
            "yards and caught 99 more: 42.7, the second-best start of the week. Josh Allen scored "
            "23.34 with Tyler Shough (10.98) on the bench, the right call this time. Tony Pollard 19.9 "
            "and Xavier Hutchinson 13.8 at flex. Kyren Williams ($32) ran for 23 yards, 4.2. Malik "
            "Nabers 5.9. And the monument has been touched. $95 of FAAB, a monument by last week, and "
            "on Wednesday Chris spent $6 of it: Darren Waller ($5) started at tight end for 3.4 and the "
            "Ravens ($1) for 7.04. 10.44 points for $6. 142.48, 96.2 percent, 2-0. Barrett played a "
            "perfect lineup, 100.0 percent, and it scored 125.52. Chuba Hubbard 31.7, Amon-Ra St. Brown "
            "23.8, Brock Bowers ($39) 2.8, the worst money of the week at tight end. Tre' Harris, added "
            "Saturday night, started for 11.1. Six straight head-to-head wins, over. He cleared the "
            "median by 0.95, the closest margin in the league, and stays 10-0 against it. Both teams "
            "are 18-2.",
        7: "George Pickens caught eleven balls for 145 yards and three touchdowns: 39.0, the best "
           "flex of the week. Chase Brown scored 24.3, DJ Moore 17.4 and Cam Little kicked 170 yards "
           "of field goals for 21.0. Then Drake Maye, last week three touchdowns and three "
           "interceptions, threw for 48 yards: 3.02 on a 21.79 projection, the worst start of the week. "
           "On Monday at 3:38 Nishil added Justin Herbert and benched him. 16.26. Omar Cooper Jr. "
           "started and did not record a stat. 22.14 points of regret and 2-0 anyway, 142.96, his "
           "second sweep of the season. Maclane lost his fourth straight head-to-head. Aaron Rodgers "
           "15.62, Ryan Flournoy 16.1, Jonathan Taylor ($62) 11.3. Tyler Allgeier started at running "
           "back for 1.4. On the bench, a museum: Justice Hill, claimed for $0 on Saturday, the third "
           "time Maclane has added him this season, 6.3 a week after he scored 19.5 on Andrew's "
           "bench. KaVontae Turpin, claimed for $0 on Friday after Abhishek cut him, 2.72. "
           "Demarcus Robinson 0.00. 118.76, 0-2. The best lineup scores 123.66 and also goes 0-2.",
        14: "Six straight head-to-head losses, and then Greg (IR) drew Jon. Brock Purdy ($3) threw "
            "for 389 yards: 31.66. Blake Corum scored 20.4 and Bhayshul Tuten 18.8. The Bills, a $4 "
            "Wednesday claim, 14.52. Arvell Reese, $2, 8.5 at IDP. Then wide receiver: Jalen Coker "
            "started and ran for three yards, 0.3, and Germie Bernard started at flex for 1.0, while "
            "Omarion Hampton ($47) ran for 105 yards and a touchdown on the bench, 18.0. Josh Jacobs, "
            "last week's projected zero, is on injured reserve, which is at least honest. David Njoku "
            "was added Monday afternoon and scored 0.00 on the bench. 127.18, 2-0, cleared the median "
            "by 2.61. Jon scored 100.86, the lowest score in the league, 0-13 in all-play, with a "
            "perfect lineup for the third week running. Perfect again for the same reason: all five "
            "bench players scored zero. Colston Loveland, Courtland Sutton, Bo Nix, David Montgomery, "
            "Dontayvion Wicks. Adonai Mitchell, the $20 zero, scored 7.4. The one week he shows up, the "
            "team does not. A.J. Brown 3.7: 18.3 points in ten weeks for $45, $2.46 a point, the worst "
            "money in the league. 4-16, 1-9 against the median.",
        5: "The house reopened. Patrick Mahomes, a $3 auction quarterback, threw five touchdowns for "
           "348 yards: 35.42. Deebo Samuel ran one in and caught one, 26.04. Derrick Henry, who threw "
           "for minus three yards last week, scored twice: 16.5. Drake London 14.9. Devin Lloyd 11.0 at "
           "IDP. Evan McPherson, added Wednesday, kicked for 7.4. 155.24, 2-0, three straight 0-2 weeks "
           "finished. The bench still had a running back problem: Kaelon Black ($12 last week) 13.6 "
           "on the bench for the second straight week, Aaron Jones 12.0, while Breece Hall started for "
           "13.3. Konata Mumpfield, a $5 claim, 10.6 on the bench. Chris Olave ($32) 4.5 in the "
           "lineup. 14.60 of regret, which this week counted as restraint. Abhishek lost by 33.58. "
           "Trevor Lawrence threw for 352 yards, 27.78, and Isaiah Likely ($3) caught nine balls for "
           "24.2. Then Sunday morning: at 8:53 Khalil Herbert, at 9:00 Barion Brown, both straight "
           "into the lineup. Herbert returned kicks for 168 yards, 10.42. Brown returned them for 28, "
           "1.12 at flex. Tank Dell 3.6 at the other flex. 121.66 against a 101.19 projection, the "
           "lowest projection in the league, beaten by twenty points, and still 0-2. At 5:24 on "
           "Tuesday morning he cut Savion Williams.",
        6: "Three straight wins for the team the model ranked fourteenth in August. Jaxon Smith-Njigba "
           "caught eight balls for 171 yards, 29.1. Parker Washington 27.1, James Cook 23.7, C.J. "
           "Stroud ($1) 21.44, Stefon Diggs 17.3. Chris Boswell, a $3 claim, 6.5. 164.48, 12-1 in "
           "all-play, 2-0. The bench: Alvin Kamara ($1) scored two touchdowns, 14.9, while Bam Knight "
           "started at running back for 2.4. Pat Freiermuth, added Wednesday, 10.5 on the bench while "
           "Travis Kelce started for 4.0. Keenan Allen benched again, 8.6. 19.00 points of regret, "
           "won by 40.86 anyway. Nathan finally solved the Kirk Cousins file, entry three: Cousins "
           "benched for 16.38, Jayden Daniels started for 22.76. Right for the first time. Lost by "
           "40.86. The Colts, a $0 claim, scored a touchdown, 17.76. Tutu Atwell, Nathan's last $7, "
           "3.6 at flex. Tyler Warren 1.4 at tight end on an 11.40 projection. Wan'Dale Robinson 2.5. "
           "Malachi Fields 7.7 on the bench. 123.62, missed the median by 0.95, 0-2, and $0 of FAAB "
           "left. Down two to seventh. The best luck in the league is starting to run out.",
        3: "174.40. The highest score of the week and the second-highest of the season, 13-0 in "
           "all-play, and the biggest win of the week, 63.84. Christian McCaffrey caught 161 yards "
           "and two touchdowns and ran for 62 more: 46.3, the best start of Week 10. Joe Burrow threw "
           "for 409 yards and four touchdowns, 34.16. Ja'Marr Chase caught eleven for 231 yards, 31.6. "
           "Then the bench, because it is Will. Last week Josh Downs started for 3.9 and DeMario "
           "Douglas ($40) scored 13.7 on the bench. This week Douglas started for 0.9 and Downs scored "
           "13.7 on the bench. The exact number, the other way round. Matthew Stafford ($1) threw "
           "three touchdowns on the bench, 20.76. Seth McGowan 17.64 on the bench. Jason Myers kicked "
           "for 3.0. The best lineup scores 194.64, 15.36 more than the season high, sitting on a "
           "bench. 89.6 percent, 20.24 of regret. Up three to fifth, still the worst luck in the "
           "league. Andrew: sixteen adds, two of them Broncos on a bye, Geno Smith at quarterback for "
           "148 yards and 5.92, Chris Rodriguez Jr. 0.5 at running back. The Vikings, a $5 claim, "
           "scored 22.4, the best defense of the week, and Myles Price, added Saturday, 16.9. Puka "
           "Nacua on injured reserve, Caleb Williams, D'Andre Swift and Luther Burden on bye. Kaleb "
           "Johnson cost $4 on Wednesday and was gone before Sunday. A perfect lineup, 110.56, 1-12 in "
           "all-play, 0-2. Down three.",
    },

    "sections": {
        "awards": "One per team. Nobody got off.",
        "power": "Season to date. Best lineup is your record if you had started your best possible lineup "
                 "every week. The tax is the wins you left on your own bench.",
        "median": "Week 10's line was 124.57. Barrett cleared it by 0.95 and Nathan missed it by 0.95. "
                  "Last week it split 0.88 both ways. Barrett lost his game and got a win here; Greg "
                  "(Miley) won his and lost here. Six teams swept, six got swept. Right of the line is a win.",
        "standings": "Week 10 scoring, both results, and how much of your own roster you managed to "
                     "start. Efficiency is what you scored over what your best legal lineup would have "
                     "scored. Injured reserve does not count against you. Four teams hit 100.0 percent: "
                     "Barrett, Greg (Miley), Andrew and Jon. Andrew and Jon were the two lowest scores "
                     "in the league.",
        "bench": "126.14 points of lineup regret this week, down from 147.58. Greg (IR) leads with 22.40, "
                 "mostly Omarion Hampton. Will's 20.24 includes a three-touchdown quarterback.",
        "faab": "Every dollar of Week 10, audited. $78 spent, 47 adds, sixteen of them Andrew's. The "
                "biggest bid, $30, started and scored 6.14.",
        "money": "Auction dollars against everything each player has scored so far, started or not. "
                 "Brock Purdy: $3, 207.96 points. A.J. Brown: $45, 18.3.",
        "studs": "The best and worst starts of Week 10, measured against what Yahoo thought they would "
                 "do. Christian McCaffrey beat his projection by 27.38. Drake Maye missed his by 18.77.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        2: "Perfect lineup, 125.52, lost to Chris. Saved by the median by 0.95. Still 10-0 against "
           "it. Keeps first on a loss.",
        10: "Beat Barrett by 16.96, back to 18-2. Spent $6 of the $95 monument for 10.44 points. "
            "Gibbs 42.7.",
        6: "Ranked fourteenth in August, third now. Three straight wins. Kamara 14.9 on the bench, "
           "won by 40.86 anyway. Up one.",
        5: "Mahomes ($3) five touchdowns, 35.42. The house reopened. Kaelon Black benched again for "
           "13.6. Up two.",
        3: "174.40, 13-0, won by 63.84. Left a 194.64 lineup on the table. Douglas and Downs swapped "
           "13.7s. Up three.",
        1: "Sixteen adds. Two Broncos on a bye. Perfect lineup, 110.56, lost by 63.84. Down three.",
        4: "Benched Kirk Cousins and was right for once. Lost by 40.86, missed the median by 0.95. "
           "$0 FAAB. Down two.",
        8: "Four straight head-to-head losses. Justice Hill, added for the third time, 6.3 on the "
           "bench. Down one.",
        14: "Six-game skid over. Purdy ($3) 31.66. Benched Omarion Hampton for 18.0, started Jalen "
            "Coker for 0.3. Up two.",
        12: "Two Sunday-morning adds straight into the lineup: 10.42 and 1.12. Beat the lowest "
            "projection in the league by 20, 0-2. Down one.",
        11: "Started the right quarterback at last. Perfect lineup, 116.82. Sunk by the median by "
            "7.75. Up one.",
        7: "Pickens 39.0. Drake Maye 48 passing yards. Benched Justin Herbert for 16.26. 2-0 anyway. "
           "Up one.",
        9: "Started Emmett Johnson, 33.1, and lost by 3.42. $30 for Corey Kiner's 6.14. Streak over. "
           "Down three.",
        13: "Third straight perfect lineup, 100.86, league low. Adonai Mitchell scored 7.4. The team "
            "did not.",
    },

    "awards": [
        {"title": "Sixteen Adds, Two Byes", "emoji": "🛒",
         "winner": "Hail Mary",
         "line": "Sixteen pickups in one week. On Sunday he added J.K. Dobbins and Pat Bryant. Denver was "
                 "on bye. Perfect lineup, 110.56, lost by 63.84."},
        {"title": "The 13.7 Swap", "emoji": "🔄",
         "winner": "Good Will Hunting",
         "line": "Week 9: Downs started for 3.9, Douglas benched for 13.7. Week 10: Douglas started for "
                 "0.9, Downs benched for 13.7."},
        {"title": "The Monument Opens", "emoji": "💸",
         "winner": "Leo the Cleo",
         "line": "Sat on $95 for weeks. Spent $6: Waller 3.4 and the Ravens 7.04. Beat Barrett by "
                 "16.96 anyway. 18-2."},
        {"title": "Saved By 0.95", "emoji": "🛟",
         "winner": "A dad",
         "line": "Perfect lineup, lost the game, cleared the median by 0.95. 10-0 against the median. "
                 "Brock Bowers ($39) 2.8."},
        {"title": "Right Quarterback, Wrong Week", "emoji": "🎯",
         "winner": "Kim Jong Nate",
         "line": "Benched Cousins (16.38), started Daniels (22.76). First correct call in three weeks. "
                 "Lost by 40.86, missed the median by 0.95."},
        {"title": "Fourteenth In August", "emoji": "📈",
         "winner": "Bend The Knee 🐲🔥",
         "line": "The model's last-place team is third. 164.48, three straight wins. Kamara ($1) 14.9 and "
                 "Freiermuth 10.5 on the bench."},
        {"title": "The House Reopened", "emoji": "🏠",
         "winner": "The Asshouse Always Wins",
         "line": "Mahomes ($3) five touchdowns, 35.42. 155.24, 2-0 after three straight 0-2 weeks. "
                 "Kaelon Black benched for 13.6, again."},
        {"title": "The Emmett Johnson File, Final Entry", "emoji": "📁",
         "winner": "Whole Milk 🥛",
         "line": "Started him at last. 33.1. Lost by 3.42. $30 Corey Kiner started for 6.14. Three tight "
                 "ends for 6.7."},
        {"title": "Perfect And Sunk", "emoji": "⚓",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Goff over Young, Hunter over Bolton, 100.0 percent. 116.82. Missed the median by 7.75, "
                 "the only team it sunk."},
        {"title": "Benched On Arrival", "emoji": "🪑",
         "winner": "FreeGucci",
         "line": "Added Justin Herbert Monday afternoon and benched him for 16.26. Started Drake Maye: 48 "
                 "yards, 3.02. Won by 24.2."},
        {"title": "The Hampton Exemption", "emoji": "🧊",
         "winner": "The Injured Reserved",
         "line": "Omarion Hampton ($47) 18.0 on the bench. Jalen Coker 0.3 and Germie Bernard 1.0 "
                 "started. Won by 26.32 anyway."},
        {"title": "Other People's Bench", "emoji": "🗑️",
         "winner": "Mac Daddy",
         "line": "Claimed Justice Hill (third time) and KaVontae Turpin (second) for $0. Benched both. "
                 "Four straight losses."},
        {"title": "Sunday Morning Specials", "emoji": "🥞",
         "winner": "ShakeNBake",
         "line": "Khalil Herbert at 8:53, Barion Brown at 9:00, both started. 10.42 and 1.12. Beat the "
                 "league's lowest projection by 20, 0-2."},
        {"title": "Perfect, Three Times", "emoji": "💯",
         "winner": "Fwamming Gwaggon",
         "line": "Third straight 100.0 percent lineup. 100.86, league low, 0-13. Adonai Mitchell finally "
                 "scored: 7.4."},
    ],

    # Unlocked & Loaded, the weekly newsletter (newsletter.html). Team cards come from the
    # blurbs and awards above; this is only what the newsletter adds on top.
    "newsletter": {
        "intro": "Andrew made sixteen adds and two of them were on a bye. Chris beat Barrett and now they "
                 "are both 18-2. Will scored 174.40 and still left twenty points on his bench. Find your "
                 "team below; everyone got one.",
        "next": [
            [2, 6, "18-2 against the hottest team in the league. Darrius has won three straight and was "
                   "ranked last in August. Barrett has not lost to the median all season."],
            [3, 10, "Week 10's high score against the other 18-2. Will, start the guy who scores 13.7. "
                    "Chris, $89 is still a lot of money."],
            [12, 4, "Nathan has $0 of FAAB and finally benched Cousins correctly. Abhishek has a Sunday "
                    "morning habit. Both went 0-2 last week."],
            [1, 9, "Sixteen adds against $40 on Corey Kiner. Andrew, check the bye weeks first. Anuj, "
                   "keep starting Emmett Johnson."],
            [5, 13, "The house reopened against three straight perfect lineups that keep losing. Jon has "
                    "$8. Tom has Mahomes."],
            [7, 11, "Nishil benched a quarterback he picked up on Monday. Greg (Miley) has $90 and no "
                    "adds. Somebody spend something."],
            [8, 14, "Four straight losses against the team that just ended six. Maclane, Justice Hill is "
                    "on your bench again. You know what to do. You have known since Week 3."],
        ],
    },

    "waiver_note": (
        "Week 11 waivers process Tuesday night. Greg (Miley) has $90, the most in the league now that "
        "Chris spent six. Hail Mary has $74 and sixteen fresh drop candidates. Nathan has $0. "
        "None of this is advice."
    ),
}

WEEK11 = {
    "headline": "Darrius Missed The Median By Four Cents. DK Metcalf Scored 0.7 At Flex.",
    "video": {
        "src": "video/2026-wk11.mp4",
        "poster": "video/2026-wk11.jpg",
        "seconds": 73,
        "title": "Week 11, narrated",
        "blurb": "All fourteen teams, a median split by four cents both ways, Jon's fourth straight perfect "
                 "lineup at 70.80, and Justice Hill finally starting for somebody. Sound on. "
                 "Music: Funk Game Loop by Kevin MacLeod (incompetech.com), CC BY 4.0.",
    },
    "kicker": "(122.20 against a 122.24 line. Alvin Kamara scored 6.7 on his bench. Metcalf caught one ball for two yards.)",
    "tldr": [
        ["🪙", "Darrius missed the median by 0.04. DK Metcalf ($19) started for 0.7. Kamara 6.7 on the bench."],
        ["🛟", "Nishil cleared it by the same 0.04, lost his game, and went 1-1 anyway."],
        ["🕳️", "Jon: 70.80, a perfect lineup, 0-13. Fourth straight 100 percent week."],
        ["📦", "Maclane dropped Justice Hill. Nishil paid $3 and started him: 15.6. Maclane has lost five straight."],
        ["👑", "Barrett: 20-2, 11-0 against the median. His $1 bye-week quarterback scored 22.22."],
    ],
    "lede": (
        "The line was 122.24. Nishil scored 122.28 and Darrius scored 122.20. Four cents above, four "
        "cents below, the closest the median has been all season (Week 3 split it 0.26 both ways). "
        "Darrius started DK Metcalf ($19) at flex: one catch, two yards, 0.7. Alvin Kamara scored 6.7 "
        "on his bench. Swap them and he clears it by almost six. He lost to Barrett too, 0-2. Nishil "
        "lost to Greg (Miley) by 10.02 and got a win from the median for four cents. Jon scored 70.80, "
        "the second-lowest score of the season behind his own 68.94, with a perfect lineup for the "
        "fourth week running, and Tom beat him by 75.56. Barrett is 20-2 and has never lost to the "
        "median. Chris is 19-3 and lost to it by 4.60 with Tyler Shough on his bench. Will went from "
        "174.40 to 89.66. And Justice Hill, added by Maclane three times this season and benched every "
        "time, got dropped, claimed by Nishil for $3, started, and scored 15.6."
    ),

    "games": {
        11: "Four cents. Nishil lost this game and won the week's closest argument anyway. Justin "
            "Herbert, the Monday pickup he benched last week for 16.26, started and threw two "
            "touchdowns and ran one in: 22.44. George Pickens 21.3, DJ Moore 19.1, Cam Little 13.4. "
            "Then Justice Hill. Maclane added him three times, benched him three times, and cut him. "
            "Nishil claimed him at 3:51 on Friday morning for $3 and started him: 69 yards, a "
            "touchdown, 15.6. Six adds this week, 49 moves, tied with Andrew for the most in the "
            "league. Emari Demercado ($6) and Kalif Raymond were both gone before Sunday. 122.28, "
            "0.04 over the line, 1-1. Greg (Miley) started Jared Goff over Bryce Young again, right "
            "again: 20.36 to 16.96. Javonte Williams 22.6, Tetairoa McMillan 16.1, and the 49ers, "
            "picked up for nothing on Thursday night, scored a touchdown: 16.14. 132.30, 2-0, and he "
            "still has $90 of FAAB. He has spent $10 all season. His best-lineup record is 16-6. His "
            "real one is 9-13. That gap, seven wins, is the biggest in the league.",
        2: "Barrett's quarterback was on bye, so on Wednesday he paid $1 for Cam Ward. Ward threw two "
           "touchdowns and ran one in: 22.22. The Bears ($4) scored 16.58. Chuba Hubbard ran for two "
           "touchdowns, 27.0. Evan Engram was added at 12:17 on Sunday and started: 10.4. Ladd "
           "McConkey 18.2. The one miss: Ja'Kobi Lane, a $6 claim, started and did not record a stat. "
           "134.70, 2-0, 20-2, 11-0 against the median. Darrius lost by 12.50 and then lost the "
           "median by four cents. Travis Kelce caught two touchdowns, 22.4. C.J. Stroud ($1) 21.46. "
           "Then flex: DK Metcalf, $19, one catch for two yards, 0.7. Keenan Allen 5.3 at the other "
           "flex. On the bench: Kamara 6.7, Pat Freiermuth 6.5. The best lineup scores 129.70 and "
           "goes 1-1. 122.20, 0-2. He is 91-52 in all-play, third in the league, and 5-6 head to "
           "head.",
        12: "Ashton Jeanty caught 90 yards and ran for 79: 25.4, 13.99 over his projection. Mike Evans "
            "20.9. Saquon Barkley 13.5. Trevor Lawrence threw two interceptions, 14.74. On Wednesday "
            "Abhishek added the Cowboys and benched them: 10.68 on the bench while the Bengals "
            "started for 7.1. Chig Okonkwo 8.6 on the bench, Isaiah Likely 4.0 at tight end. Tank "
            "Dell, flex, 5.2. Patrick Queen ($1) 3.5. 127.14, 2-0. Nathan solved the Kirk Cousins "
            "file again: benched him for 8.4, started Jayden Daniels for 17.06. Then he benched the "
            "Broncos, who scored a touchdown, 16.86, and started the Colts for 7.54. CeeDee Lamb "
            "25.7. Emeka Egbuka ($25) 2.8. Tyler Warren 2.7. 111.30, 0-2, two straight losses, $0 of "
            "FAAB.",
        10: "Last week Josh Allen outscored Tyler Shough and the note said Chris made the right call. "
            "This week Allen threw two interceptions for 14.16 and Shough scored 15.28 on the bench. "
            "Jahmyr Gibbs ran in two, 25.8. Malik Nabers 15.0, Tony Pollard 12.0. Wil Lutz and Elic "
            "Ayomanor, both added Wednesday morning, started: 8.8 and 4.2. The Steelers ($3) 11.68. "
            "117.64, 1-1, missed the median by 4.60. The best lineup clears it by 0.30. Still 19-3, "
            "10-1 head to head, $86 left. Will scored 89.66 a week after 174.40. Same Joe Burrow, "
            "19.9. Same Christian McCaffrey, 13.2 after 46.3. Ja'Marr Chase ($63) caught five for "
            "31 yards, 5.6, 14.19 under projection, the worst start of the week. Josh Downs started "
            "this time, 7.9. Gunnar Helm, added Friday, 2.4 at tight end. A perfect lineup. Last week "
            "his bench held 194.64. This week his best possible lineup was the one he played, and it "
            "went 1-12 in all-play. Down six.",
        14: "Last week Greg (IR) started Jalen Coker and Germie Bernard for 1.3 combined. This week he "
            "benched them: Coker 6.7, Bernard 7.0. He started Jordyn Tyson (1.5) and Kyle Monangai "
            "(1.8) instead. Wrong both weeks, in opposite directions. It did not matter. Jonah "
            "Coleman, a $1 auction back, ran for 111 yards and three touchdowns: 33.9, 17.31 over "
            "projection, the best start of the week against projection. Brock Purdy ($3) threw three "
            "more, 22.2. Tyler Bass kicked 165 yards of field goals, 18.5. Mark Andrews, the $8 "
            "claim, 2.4. 127.18, 2-0, two straight. Maclane has lost five straight. KaVontae Turpin, "
            "the $0 claim he benched last week for 2.72, scored a rushing touchdown and returned "
            "134 yards on the bench: 16.46. Ryan Flournoy started at wide receiver for 1.6. Jonathan "
            "Taylor ($62) 4.7. Garrett Wilson 5.4, DeVonta Smith 6.6. 18.06 points of regret, the "
            "most in the league, 83.3 percent, the worst efficiency in the league. And Justice Hill "
            "scored 15.6 for somebody else. 90.32, 0-2. Down four.",
        9: "Anuj started Emmett Johnson for the second straight week, and this time it counted: "
           "105 rushing yards, a touchdown, 23.3. Dak Prescott threw four touchdowns and ran in "
           "another: 35.9, the best start of Week 11. Bucky Irving 17.5, Jameson Williams 17.3. The "
           "Chiefs ($8) 9.06, Caleb Downs ($3) 6.0 at IDP. Mike Gesicki, $21 two weeks ago, 10.2 at "
           "flex after 3.5 in his first two starts. A perfect lineup, 144.06, 12-1 in all-play, 2-0. Up "
           "four. Andrew made five adds, down from sixteen. Michael Mayer, a $0 claim, started at "
           "tight end: one catch, four yards, 0.9. Mike Washington Jr., added Friday, 4.2 at running "
           "back. Luther Burden 3.3. Dohnte Meyers was added at 10:50 on Monday morning and scored "
           "8.9 on the bench. Antonio Williams 17.7 and Chimere Dike 16.38 tried. 97.90, 0-2, two "
           "straight losses, and still fifth.",
        5: "The biggest win of the week and the second biggest of the season, 75.56. Patrick Mahomes "
           "($3) threw for 324 yards and three touchdowns, 24.96. The Texans allowed under seven "
           "points: 17.32. Breece Hall 17.5, Derrick Henry 17.1, Chris Olave 16.7, Khalil Shakir "
           "13.8. Samaje Perine, added Thursday, 12.2 on the bench. 146.36, the high score, 13-0 in "
           "all-play, 2-0, 97.5 percent. Jon scored 70.80. Two starters scored zero: Courtland "
           "Sutton and Juwan Johnson. Jaylen Warren 3.9. Chase McLaughlin, added at 5:32 on "
           "Thursday morning, kicked three extra points: 3.0. And it was a perfect lineup, 100.0 "
           "percent, the fourth week in a row, for the same reason as last week: every player on "
           "the bench scored zero. A.J. Brown, Tyler Higbee, Bijan Robinson, Deshaun Watson, "
           "Dontayvion Wicks. 0-13 in all-play, 1-10 against the median, 4-18.",
    },

    "sections": {
        "awards": "Fourteen teams, fourteen awards. Nobody walked.",
        "power": "Season to date. Best lineup is your record if you had started your best possible lineup "
                 "every week. The tax is the wins you left on your own bench.",
        "median": "Week 11's line was 122.24. Nishil cleared it by 0.04 and Darrius missed it by 0.04, the "
                  "closest split of the season. Nishil lost his game and got a win here; Chris won his and "
                  "lost here by 4.60. Six teams swept, six got swept. Right of the line is a win.",
        "standings": "Week 11 scoring, both results, and how much of your own roster you managed to start. "
                     "Efficiency is what you scored over what your best legal lineup would have scored. "
                     "Three perfect lineups: Anuj at 144.06, Will at 89.66 and Jon at 70.80.",
        "bench": "82.56 points of lineup regret, down from 126.14. Maclane leads with 18.06, most of it "
                 "KaVontae Turpin.",
        "faab": "Every dollar of Week 11, audited. $48 spent on 33 adds. The two biggest bids, $8 each: "
                "Mark Andrews 2.4, the Chiefs 9.06. A $6 claim started and scored zero.",
        "money": "Auction dollars against everything each player has scored so far, started or not. "
                 "Brock Purdy: $3, 230.16 points. A.J. Brown: $45, 18.3, and zero more this week.",
        "studs": "The best and worst starts of Week 11 against what Yahoo expected. Jonah Coleman beat "
                 "his projection by 17.31. Ja'Marr Chase missed his by 14.19.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        2: "20-2. 11-0 against the median. $1 Cam Ward 22.22 on a bye week. Still first.",
        10: "Benched Shough for 15.28, started Allen for 14.16. Lost the median by 4.60. 19-3 anyway.",
        6: "Missed the median by 0.04. Metcalf 0.7 at flex, Kamara 6.7 on the bench. 0-2.",
        5: "146.36, 13-0, won by 75.56. Mahomes ($3) three more. W2.",
        1: "Five adds, down from sixteen. $0 Michael Mayer started for 0.9. 0-2, up one somehow.",
        14: "Started Coker and Bernard for 1.3, then benched them for 13.7. Coleman ($1) 33.9 bailed "
            "him out. Up three.",
        4: "Got the Cousins call right again. Benched the Broncos for 16.86. 0-2, $0 left.",
        12: "Bought the Cowboys Wednesday, benched them for 10.68. Jeanty 25.4 covered it. 2-0. Up two.",
        9: "Started Emmett Johnson and won. Dak 35.9. Perfect lineup, 144.06. Up four.",
        11: "Goff over Young, right again. Free 49ers, 16.14. $90 still unspent. Best-lineup 16-6, real 9-13.",
        3: "174.40 to 89.66 in one week. Perfect lineup, 1-12. Chase ($63) 5.6. Down six.",
        8: "Five straight losses. Benched Turpin for 16.46. Cut Justice Hill, who scored 15.6 elsewhere. "
           "Down four.",
        7: "Lost by 10.02, saved by four cents. Started Maclane's ex, Justice Hill: 15.6. 49 moves.",
        13: "70.80. Perfect lineup, fourth straight, because the bench scored zero again. 4-18.",
    },

    "awards": [
        {"title": "Four Cents", "emoji": "🪙",
         "winner": "Bend The Knee 🐲🔥",
         "line": "122.20 against a 122.24 line. DK Metcalf ($19) started: one catch, two yards, 0.7. "
                 "Kamara scored 6.7 on the bench. 0-2."},
        {"title": "Rescued By A Rounding Error", "emoji": "🧮",
         "winner": "FreeGucci",
         "line": "Lost by 10.02, cleared the median by 0.04. Six adds, 49 moves, and the one that worked "
                 "was Maclane's leftover."},
        {"title": "Justice Served Elsewhere", "emoji": "📦",
         "winner": "Mac Daddy",
         "line": "Added Justice Hill three times, benched him three times, cut him. He scored 15.6 for "
                 "Nishil. Turpin 16.46 on the bench. Five straight losses."},
        {"title": "The Zero Bench, Four Weeks Running", "emoji": "🕳️",
         "winner": "Fwamming Gwaggon",
         "line": "70.80, 0-13, a perfect lineup. Two starters scored zero. All five bench players "
                 "scored zero. 1-10 against the median."},
        {"title": "Lights Out", "emoji": "💡",
         "winner": "The Asshouse Always Wins",
         "line": "146.36, the high score, won by 75.56. Mahomes, a $3 auction quarterback, 24.96. "
                 "Texans 17.32."},
        {"title": "The $1 Bye-Week Fix", "emoji": "🏷️",
         "winner": "A dad",
         "line": "Quarterback on bye, paid $1 for Cam Ward: 22.22. 20-2 and still unbeaten against "
                 "the median."},
        {"title": "Same Choice, Other Answer", "emoji": "🔁",
         "winner": "Leo the Cleo",
         "line": "Allen over Shough was right last week. This week: Allen 14.16, Shough 15.28 benched. "
                 "Missed the median by 4.60."},
        {"title": "Gravity", "emoji": "📉",
         "winner": "Good Will Hunting",
         "line": "174.40 last week with 194.64 on the table. 89.66 this week, and that was his best "
                 "possible lineup. Ja'Marr Chase ($63) 5.6."},
        {"title": "Wrong Both Ways", "emoji": "🙃",
         "winner": "The Injured Reserved",
         "line": "Week 10: started Coker and Bernard, 1.3. Week 11: benched them, 13.7. Jonah Coleman "
                 "($1) scored 33.9 so nobody would notice."},
        {"title": "Emmett Johnson, Started And Paid", "emoji": "✅",
         "winner": "Whole Milk 🥛",
         "line": "Started him two weeks running. 23.3 and a win this time. Dak 35.9. Perfect lineup, "
                 "144.06."},
        {"title": "The Ninety-Dollar Mattress", "emoji": "💰",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "$90 of FAAB, $10 spent all season. Best-lineup record 16-6, real one 9-13. Won with "
                 "a free defense."},
        {"title": "Bought A Defense To Watch It", "emoji": "👀",
         "winner": "ShakeNBake",
         "line": "Added the Cowboys Wednesday. Benched them: 10.68. Started the Bengals: 7.1. Won by "
                 "15.84 anyway."},
        {"title": "Right Quarterback, Wrong Defense", "emoji": "🧯",
         "winner": "Kim Jong Nate",
         "line": "Benched Cousins correctly for the second time. Benched the Broncos incorrectly: "
                 "16.86. Started the Colts: 7.54. 0-2."},
        {"title": "The $0 Tight End", "emoji": "🫥",
         "winner": "Hail Mary",
         "line": "Claimed Michael Mayer for nothing and started him. 0.9. Lost by 46.16. Somehow up "
                 "one."},
    ],

    # Unlocked & Loaded (newsletter.html, archived off the nav). The Rivalry Index reads `next`.
    "newsletter": {
        "intro": "The median split four cents both ways. Jon played a perfect lineup and scored 70.80. "
                 "Barrett is 20-2. Find your team below; everyone got one.",
        "next": [
            [12, 2, "Abhishek bought a defense to bench it. Barrett buys quarterbacks for $1 and they "
                    "score 22. Good luck."],
            [1, 7, "49 moves against 49 moves, the two busiest waiver wires in the league. Andrew is 6-5 "
                   "head to head, Nishil 4-7."],
            [3, 9, "Both 8-14. Will scored 174 and then 89. Anuj finally started the right running "
                   "back. Somebody leaves this game with at least nine wins."],
            [4, 13, "Nathan has $0. Jon has a bench that scores zero. Nathan, start the Broncos if you "
                    "still have them."],
            [5, 8, "The high score against five straight losses. Maclane, Turpin is on your bench. "
                   "You know what happened last time."],
            [6, 10, "Darrius lost the median by four cents. Chris is 19-3. Darrius, start Kamara."],
            [11, 14, "The Greg Bowl. One Greg has $90 he will not spend. The other benched the right "
                     "receivers and started the wrong ones. Both won last week."],
        ],
    },

    "waiver_note": (
        "Week 12 waivers process Tuesday night. Greg (Miley) still has $90, Chris $86, Andrew $71, "
        "Darrius $64. Nathan has $0. Justice Hill is rostered now, so Maclane can stop. "
        "None of this is advice."
    ),
}

WEEK12 = {
    "headline": "Maclane Scored 181.76. Jon Benched Bijan And Scored 58.36.",
    "video": {
        "src": "video/2026-wk12.mp4",
        "poster": "video/2026-wk12.jpg",
        "seconds": 70,
        "title": "Week 12, narrated",
        "blurb": "The season high and the season low on the same Sunday, a median split by twenty cents both "
                 "ways, Darrius taking our advice, and all fourteen teams. Sound on. "
                 "Music: Funk Game Loop by Kevin MacLeod (incompetech.com), CC BY 4.0.",
    },
    "kicker": "(Highest score of 2026, lowest score of 2026, one week apart on the calendar and zero weeks apart "
              "in reality. The median was 131.22 and two teams missed it by twenty cents in opposite directions.)",
    "tldr": [
        ["🚀", "Maclane: 181.76, the season high. Five-game losing streak over. Won by 82.80."],
        ["🪑", "Jon benched Bijan Robinson (27.3) and started two players projected for zero. 58.36, the season low."],
        ["🪞", "Last week Darrius benched Kamara for 6.7. We said start Kamara. He did: 1.8. Metcalf scored 11.1 on the bench."],
        ["🎯", "Median 131.22. Nathan cleared it by 0.20, Chris missed it by 0.20 with Shough on his bench again."],
        ["👑", "Barrett: 22-2, 12-0 against the median. Clinched."],
    ],
    "lede": (
        "Maclane had lost five straight. Then DeVonta Smith caught eleven balls for 200 yards and two "
        "touchdowns, Jonathan Taylor went from 4.7 to 32.4, and the Commanders, a $0 waiver claim, "
        "intercepted four passes: 23.12. 181.76, the highest score of the season, 2.48 clear of Barrett's "
        "179.28 in Week 9. Tom, the high score last week, lost to him by 82.80, the second-biggest margin "
        "of 2026. At the other end, Jon finally broke his perfect-lineup streak. He left Bijan Robinson "
        "($69) on the bench, where he ran for 151 yards and scored 27.3, and started Juwan Johnson and "
        "Colston Loveland, both projected by Yahoo for exactly zero. They scored 0 and -1. 58.36, the "
        "lowest score of the season, beating his own 68.94 from Week 6. Efficiency 56.9 percent, the "
        "worst of the year by eleven points. The median was 131.22. Nathan scored 131.42 and Chris "
        "131.02. Chris benched Tyler Shough again, again Shough outscored Josh Allen (14.22 to 5.54), "
        "and he has now missed the median two weeks running. Barrett is 22-2 and has still never lost to it."
    ),

    "games": {
        8: "Five straight losses, and then the best score anybody has posted all year. DeVonta Smith, "
           "13.37 projected, caught 11 for 200 yards and two touchdowns: 40.5. Jonathan Taylor ($62), 4.7 "
           "last week, ran for 133 and two scores: 32.4. The Commanders, claimed for $0 on Wednesday, picked "
           "off four passes and scored a touchdown: 23.12. Geno Smith, also $0, 13.52. KaVontae Turpin, "
           "benched last week for 16.46, started this time: 16.36. Anthony Gould, added at 12:49 on "
           "Sunday, 10.36. Carson Schwesinger 15.5 at IDP. He still left Tyler Allgeier's 16.1 on the "
           "bench. 181.76, 2-0, 13-0 in all-play, up seven. Tom won by 75.56 last week and lost by 82.80 "
           "this week. Patrick Mahomes, $3 and 24.96 last week, threw for 174 yards: 7.16. Breece Hall "
           "($29) ran 23 yards: 2.3. Deebo Samuel 13.9 on the bench. Chris Godwin, added Sunday at 1:20, "
           "6.4 on the bench. 98.96, 0-2, down four.",
        4: "Jon's streak of perfect lineups ended at four, and it ended loudly. Bijan Robinson ($69) "
           "scored zero on his bench last week and stayed there: 151 yards, a touchdown, 27.3. In his "
           "place Jon started Juwan Johnson, who scored zero last week too, and Colston Loveland ($22), "
           "both projected for zero. Johnson 0.0, Loveland -1.0 on a fumble. Bo Nix threw two "
           "interceptions and lost a fumble: 3.46. Courtland Sutton 0.9. Chase McLaughlin kicked two "
           "extra points: 2.0. 58.36, the season low, 56.9 percent, the worst lineup of the year. 4-20, "
           "1-11 against the median, three straight losses. Nathan needed only to show up and nearly "
           "didn't: 131.42, 0.20 over the median. He benched Malachi Fields ($1), 140 yards and a "
           "touchdown, 24.0, and Devaughn Vele, added Wednesday morning, 11.2. The Cousins file, solved "
           "twice: benched him again for 10.24, started Jayden Daniels for 8.1. Wrong this time. 18.54 "
           "of regret, 2-0 anyway.",
        9: "Rhamondre Stevenson, flex, 12.45 projected: three rushing touchdowns, a receiving touchdown, "
           "109 yards, 41.0. Bucky Irving 29.7. Dak Prescott 26.54. Emmett Johnson started for the third "
           "straight week, 17.6. Sam LaPorta 12.4. 169.92, the second-best score of the week, 97.0 "
           "percent, 2-0, two straight. Up three to sixth. Will lost by 68.44. Ja'Marr Chase ($63), 20.41 "
           "projected, caught one ball for 15 yards: 2.0, the worst start of the week against projection "
           "for the second week running. Last week 5.6. Malik Washington started at flex projected for "
           "zero, 2.3. Mack Hollins, his only add, picked up at noon on Sunday and started: 10.7. 101.48, 98.1 "
           "percent. His bench held 7.84. There was nothing to start. 0-2, two straight, 3-9 head to head.",
        1: "The Vikings ($2) intercepted three passes and returned one for a touchdown: 22.26. Chris "
           "Rodriguez Jr. ran in three from flex: 21.8. D'Andre Swift 25.7, Caleb Williams 25.3. 153.70, "
           "2-0, up two to third. And the one that got away: Michael Mayer, Andrew's $0 tight end who "
           "scored 0.9 for him last week, got cut, picked up by Barrett on Sunday, started, 15.8. Andrew "
           "started Harold Fannin at tight end: 7.9. Trevor Etienne, added Sunday at 7:46 pm, -0.74 on "
           "the bench. 53 moves, tied for the most in the league. Nishil also has 53. He claimed J.J. "
           "McCarthy for $0 and started him, 13.62, then added Sam Darnold at 9:28 Sunday morning and "
           "benched him: 18.04. Justice Hill, who scored 15.6 when Nishil started him, scored 13.5 on his "
           "bench. Chase Brown 3.5, DJ Moore 2.5. 19.32 of regret. 111.84, 0-2, two straight, 7-17.",
        2: "Barrett cut Cam Ward, his $1 bye-week quarterback, and somebody else started him for 24.42. "
           "Barrett's own quarterback, Jordan Love, threw two picks: 10.62. It did not matter. Chuba "
           "Hubbard ran for 198 yards and three touchdowns: 44.0, 29.17 over projection, the best start "
           "of the week against projection. Michael Mayer, Andrew's discard, 15.8 at tight end. Spencer "
           "Shrader 16.1, Amon-Ra St. Brown 19.1, the Patriots (free, Thursday) 14.12. The one miss: "
           "$15 on Brandon Aiyuk, not active, benched, 0.0, and $6 on Jack Bech, benched, 0.8. $21 for 0.8 "
           "points. 151.54, 2-0, 22-2, 12-0 against the median, clinched. Abhishek played a 98.9 percent "
           "lineup and lost by 36.14. Saquon Barkley ($52) ran seven yards: 0.7. Isaiah Likely 3.5 at "
           "tight end. Ka'imi Fairbairn kicked 171 yards of field goals, 19.1, the only reason this was "
           "close. Three adds, Kyle Pitts 3.4 and Brian Thomas Jr. 1.2 on the bench, David Bailey 7.5. "
           "His best possible lineup was 116.70. 0-2, down three.",
        10: "Same file, third week. Chris started Josh Allen: 81 passing yards, two interceptions, 5.54. "
            "Tyler Shough scored 14.22 on his bench. Last week it was 14.16 to 15.28. Jahmyr Gibbs ran "
            "for 205 yards and three touchdowns: 48.7, the best start of Week 12. The Giants ($2) "
            "returned one for a score, 13.94. 131.02, 0.20 under the median, 1-1. Two straight weeks "
            "sunk by it after missing it once in ten. Darrius lost by 12.80 and it is partly our fault. "
            "Last week he started DK Metcalf over Alvin Kamara and Metcalf scored 0.7. We told him, in "
            "writing, to start Kamara. He started Kamara: 1.8. Metcalf scored 11.1 on the bench. Pat "
            "Freiermuth started at the other flex: 0.6. C.J. Stroud ($1) 24.54, Jaxon Smith-Njigba "
            "24.3. 118.22, 0-2, two straight. 96-60 in all-play, third in the league. 5-7 head to head.",
        11: "The Greg Bowl. Greg (Miley) has started Jared Goff over Bryce Young three weeks running and "
            "was right twice. Not this time: Goff 16.82, Young 20.16 on the bench. Nick Bolton 13.0 on "
            "the bench too. 54.16 of bench points, 13.74 of regret, and still enough: Javonte Williams "
            "32.8, Rome Odunze 23.7, the 49ers sacked somebody nine times, 17.52. 152.74, 2-0, three "
            "straight, $90 of FAAB untouched. Greg (IR) lost by 8.80 with 29.00 points of regret, the "
            "second most in the league. Last week he benched Jalen Coker for 6.7. This week he benched "
            "him for 27.2, and Kyle Monangai for 15.4, and started Jordyn Tyson for 5.3. Cam Ward, "
            "Barrett's leftover, added Sunday at 9:01, 24.42. Blake Corum 29.5. 143.94, 1-1, saved by "
            "the median. Both Gregs: real record 11-13, best-lineup record 18-6. Seven wins each left "
            "on the bench, tied for the most in the league.",
    },

    "sections": {
        "awards": "Fourteen teams, fourteen awards. Somebody had to get the 58.36 one.",
        "power": "Season to date. Best lineup is your record if you had started your best possible lineup "
                 "every week. The tax is the wins you left on your own bench.",
        "median": "Week 12's line was 131.22, the third-highest of the season. Nathan cleared it by 0.20 "
                  "and Chris missed it by 0.20. Greg (IR) lost his game and got a win here. Six swept, six "
                  "got swept. Right of the line is a win.",
        "standings": "Week 12 scoring, both results, and how much of your own roster you managed to start. "
                     "Efficiency is what you scored over what your best legal lineup would have scored. "
                     "Nobody was perfect. Jon was 56.9 percent.",
        "bench": "194.66 points of lineup regret, up from 82.56. Jon leads with 44.14, most of it Bijan.",
        "faab": "Every dollar of Week 12, audited. $38 on 30 adds. The biggest bid, $15 on Brandon Aiyuk, "
                "bought a bench zero. The $0 Commanders scored 23.12.",
        "money": "Auction dollars against everything each player has scored so far, started or not. "
                 "C.J. Stroud: $1, 233.48 points. A.J. Brown: $45, 18.3.",
        "studs": "The best and worst starts of Week 12 against what Yahoo expected. Chuba Hubbard beat "
                 "his projection by 29.17. Ja'Marr Chase missed his by 18.41.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        2: "22-2, 12-0 against the median, clinched. Cut Cam Ward, signed Andrew's tight end. Fine.",
        10: "Shough over Allen on the bench, third week running. Sunk by the median twice in a row.",
        1: "Vikings ($2) 22.26, three Rodriguez touchdowns. Cut Michael Mayer, who scored 15.8 for Barrett. Up two.",
        6: "Took our advice. Started Kamara: 1.8. Metcalf 11.1 on the bench. Sorry. 0-2.",
        8: "181.76, the season high. DeVonta 40.5, $0 Commanders 23.12. Streak over. Up seven.",
        9: "Rhamondre 41.0 at flex. 169.92, 2-0, two straight. Up three.",
        4: "Benched Malachi Fields for 24.0 and Cousins for 10.24. Cleared the median by 0.20. 2-0.",
        5: "Won by 75.56, then lost by 82.80. Mahomes 7.16. Down four.",
        14: "Benched Coker again, this time for 27.2. 29.00 of regret. Saved by the median.",
        11: "Wrong about Goff for once. Won the Greg Bowl anyway. $90, still untouched.",
        12: "98.9 percent and lost by 36.14. Saquon ($52) 0.7. The lineup was right. The roster was the problem.",
        3: "Chase ($63) 2.0, worst start of the week, again. Bench held 7.84. Nothing to fix.",
        7: "Added Darnold Sunday, benched him for 18.04. Justice Hill 13.5 on the bench. 7-17.",
        13: "Benched Bijan for 27.3, started two zeros. 58.36, the season low. 56.9 percent.",
    },

    "awards": [
        {"title": "Projected Zero, Delivered", "emoji": "🪑",
         "winner": "Fwamming Gwaggon",
         "line": "Benched Bijan Robinson ($69): 27.3. Started Juwan Johnson and Colston Loveland, both "
                 "projected for zero: 0.0 and -1.0. 58.36, the season low."},
        {"title": "Two Hundred Yards Of Therapy", "emoji": "🚀",
         "winner": "Mac Daddy",
         "line": "Five straight losses, then 181.76, the highest score of 2026. DeVonta Smith 40.5. $0 "
                 "Commanders 23.12."},
        {"title": "We Said Start Kamara", "emoji": "🪞",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Last week Kamara scored 6.7 on the bench. This week he started: 1.8. Metcalf, benched, "
                 "11.1. Our fault. 0-2."},
        {"title": "Shough, Again", "emoji": "🔂",
         "winner": "Leo the Cleo",
         "line": "Allen started: 81 yards, two picks, 5.54. Shough benched: 14.22. Missed the median by "
                 "0.20. Gibbs scored 48.7 for nothing."},
        {"title": "Clinched, With Spare Parts", "emoji": "🔒",
         "winner": "A dad",
         "line": "22-2. Hubbard 44.0. Andrew's discarded tight end 15.8. $21 on two bench players who "
                 "scored 0.8. Still clinched."},
        {"title": "Donor Of The Week", "emoji": "🎁",
         "winner": "Hail Mary",
         "line": "Cut Michael Mayer after 0.9. Barrett started him for 15.8. Won by 41.86 anyway behind "
                 "a $2 defense: 22.26."},
        {"title": "Twenty Cents Of Margin", "emoji": "🎯",
         "winner": "Kim Jong Nate",
         "line": "131.42 against a 131.22 line with Malachi Fields (24.0) and Kirk Cousins (10.24) on "
                 "the bench. 2-0, $0 FAAB."},
        {"title": "The Flex Of God", "emoji": "🙌",
         "winner": "Whole Milk 🥛",
         "line": "Rhamondre Stevenson, projected 12.45, scored four touchdowns: 41.0. 169.92, two straight "
                 "2-0 weeks."},
        {"title": "Boom, Then Bust", "emoji": "🎢",
         "winner": "The Asshouse Always Wins",
         "line": "Won by 75.56 last week. Lost by 82.80 this week. Mahomes 7.16, Breece Hall 2.3."},
        {"title": "Benched The Winner, Twice", "emoji": "🔄",
         "winner": "The Injured Reserved",
         "line": "Jalen Coker on the bench: 6.7 last week, 27.2 this week. Lost the Greg Bowl by 8.80 "
                 "with 29.00 of regret."},
        {"title": "The Untouchable Ninety", "emoji": "🏦",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "$90 of FAAB, still. Benched Bryce Young for 20.16. Won the Greg Bowl by 8.80 anyway."},
        {"title": "Perfect Lineup, Wrong Players", "emoji": "📐",
         "winner": "ShakeNBake",
         "line": "98.9 percent efficient. Best possible lineup: 116.70. Lost by 36.14. Saquon ($52) 0.7."},
        {"title": "Sixty-Three Dollars, Two Points", "emoji": "🧾",
         "winner": "Good Will Hunting",
         "line": "Ja'Marr Chase: one catch, 15 yards, 2.0. Worst start of the week against projection, "
                 "two weeks running."},
        {"title": "Sunday Pickup, Sunday Bench", "emoji": "🛒",
         "winner": "FreeGucci",
         "line": "Added Sam Darnold at 9:28 Sunday. Benched him: 18.04. Started the $0 McCarthy: 13.62. "
                 "Lost by 41.86."},
    ],

    # Unlocked & Loaded (newsletter.html, archived off the nav). The Rivalry Index reads `next`.
    "newsletter": {
        "intro": "Maclane set the season high, Jon set the season low, and Darrius took our lineup advice. "
                 "We apologise to one of them. Find your team below; everyone got one.",
        "next": [
            [12, 10, "Abhishek played a 98.9 percent lineup and lost by 36. Chris keeps benching the "
                     "quarterback who outscores Josh Allen. One of these habits will win."],
            [1, 14, "Andrew has 53 moves. Greg (IR) has benched Jalen Coker for 33.9 points over two "
                    "weeks. Start the receiver, Greg."],
            [2, 13, "22-2 against 4-20. Barrett has never lost to the median. Jon has beaten it once."],
            [3, 6, "Will's Chase has scored 7.6 in two weeks. Darrius has asked us to stop giving advice. "
                   "Granted."],
            [4, 8, "Nathan cleared the median by twenty cents. Maclane cleared it by fifty points. Nathan "
                   "has $0 to fix that."],
            [5, 11, "Tom went from +75.56 to -82.80 in seven days. Greg (Miley) has $90 and the patience "
                    "of a man who will never spend it."],
            [7, 9, "Nishil benches the quarterback he just added. Anuj has scored 313.98 in two weeks. "
                   "Nishil, start the Sunday pickup this time."],
        ],
    },

    "waiver_note": (
        "Week 13 waivers process Tuesday night. Greg (Miley) still has $90, Chris $84, Andrew $65, "
        "Darrius $64, Nishil $40. Nathan has $0. The trade deadline moved to Dec 5. "
        "None of this is advice. Ask Darrius."
    ),
}

WEEK13 = {
    "headline": "Greg Finally Started Jalen Coker. He Scored 1.5.",
    "video": {
        "src": "video/2026-wk13.mp4",
        "poster": "video/2026-wk13.jpg",
        "seconds": 77,
        "title": "Week 13, narrated",
        "blurb": "Coker finally starts, Cousins finally scores, a median split by 28 cents both ways, "
                 "Barrett still unbeaten by it, and all fourteen teams. Sound on. "
                 "Music: Funk Game Loop by Kevin MacLeod (incompetech.com), CC BY 4.0.",
    },
    "kicker": "(Two weeks of benching Jalen Coker for 33.9 points. One week of starting him for 1.5. The median "
              "was 112.10 and Jon, of all people, cleared it by 28 cents.)",
    "tldr": [
        ["🪦", "Greg (IR) finally started Jalen Coker: 1.5. Lost by 1.56. Benched 12.1 on the way."],
        ["📁", "The Cousins file, again. Nathan benched Kirk Cousins (22.68), started Jayden Daniels: 0.4. Won anyway."],
        ["🤏", "Abhishek beat Chris by 0.86. Chris had Xavier Hutchinson's 10.3 on his bench."],
        ["🎯", "Median 112.10. Jon cleared it by 0.28, Andrew missed it by 0.28. Both 1-1."],
        ["👑", "Barrett: 154.52, 24-2, 13-0 against the median. Four teams in, two spots left, one week to go."],
    ],
    "lede": (
        "For two weeks Greg (IR) benched Jalen Coker and watched him score 6.7 and then 27.2. We said start "
        "the receiver, Greg. He started the receiver. One catch, ten yards, 1.5. He lost to Andrew by 1.56 with "
        "Kyle Monangai (7.3) and Jordyn Tyson (4.8) on his bench, the ninth win he has left on his own bench "
        "this year, the most in the league. His best-lineup record is 20-6. His real one is 11-15. Andrew won "
        "the game and lost the median by 0.28, because the median was 112.10 and Jon scored 112.38. Jon. A "
        "perfect lineup, a Friday 4:16 am pickup (Pat Bryant, 28.5), and his second median win of the season. "
        "Nathan benched Kirk Cousins for the third straight week. Cousins threw for 382 yards: 22.68. Jayden "
        "Daniels ran for four yards: 0.4. Justin Jefferson caught 13 for 219 and saved him, 38.4, and Nathan "
        "went 2-0 with the worst lineup in the league, 80.3 percent. Abhishek beat Chris by 0.86, the closest "
        "game of the week, with Xavier Hutchinson's 10.3 sitting on Chris's bench behind Kyren Williams' 2.0. "
        "Barrett scored 154.52, the high, and is 13-0 against the median. Week 14 is the last regular-season "
        "week. Six make the playoffs. Four are in."
    ),

    "games": {
        12: "Chris lost by 0.86 and the 0.86 is on his bench. Xavier Hutchinson scored 10.3 there while Kyren "
            "Williams ($32) started and ran 14 yards: 2.0. Swap them and Chris wins by 7.44. Abhishek got "
            "29.7 from Carnell Tate ($13), 187 yards, and Saquon Barkley ($52), 0.7 last week, ran for two "
            "touchdowns: 24.3. Isaiah Likely 18.2. Nico Collins ($43) caught three balls for 15 yards: 3.0. "
            "His second running back was Anthony Tyus III, picked up Wednesday at 7:28 am, projected 0.12, who "
            "scored 1.5 on a solo tackle and an assist. A running back. On tackles. 124.34, 2-0, up two. Chris: "
            "Josh Allen 23.68, Jahmyr Gibbs 21.0, Tyler Shough on IR, so the quarterback file closed itself. "
            "123.48, 1-1, saved by the median by 11.38. 21-5.",
        1: "Andrew won by 1.56 and lost the median by 0.28 in the same afternoon. 1-1. He added eight players "
           "this week, $11 of FAAB, 61 moves on the season, the most in the league. The one that mattered, "
           "Emanuel Wilson, picked up Saturday at 3:05 pm, scored 10.7 on his bench. D'Andre Swift started: "
           "3.5. Chris Rodriguez Jr., three touchdowns last week, 2.7. Start Wilson and it is 2-0. Christian "
           "Watson 19.3, Will Reichard 14.7, Dylan Sampson ($6, Saturday) 10.8. Greg (IR): Coker 1.5, Josh "
           "Cameron 3.5, Tucker Kraft 2.7, Omarion Hampton 4.9. Brock Purdy ($3) threw four touchdowns, 29.32, "
           "and Greg got the quarterback right for once: Cam Ward scored 26.1 on the bench and Purdy beat him. "
           "Everything else was wrong. 110.26, 0-2, two straight.",
        9: "Anuj played a perfect lineup and scored 101.52, which beat exactly two teams in all-play. One of "
           "them was Nishil. Zach Charbonnet ran for two touchdowns, 26.5, and Nishil started Sam Darnold, the "
           "Sunday pickup he benched last week for 18.04. This week Darnold threw for 137 yards: 6.28. Michael "
           "Pittman, added Sunday at 4:18 pm, 3.9 on the bench. 95.94, 0-2, three straight. Anuj: Bucky Irving "
           "19.3, DeMario Douglas ($5) 10.1, Jameson Williams ($28) 2.9. 1-1, 10.58 under the median, down five.",
        4: "Nathan benched Kirk Cousins (382 yards, 22.68) and started Jayden Daniels (four rushing yards, "
           "0.4). Third week of the Cousins file. Justin Jefferson caught 13 for 219: 38.4, the best start of "
           "Week 13, 22.89 over projection. Malachi Fields, 24.0 on the bench last week, stayed there: 3.4. Devaughn "
           "Vele scored 10.5 on the bench too. 28.18 of regret, 80.3 percent, worst in the league, and 2-0 anyway. Clinched, $0 of "
           "FAAB, luckiest team in the league. Maclane posted the season high last week and the league low this "
           "week. He started Tee Higgins ($25), projected for zero: zero. Carson Schwesinger, projected zero, "
           "3.0 at IDP, cut Tuesday morning. The Lions scored 11.44 on his bench, the Commanders 5.06 in the "
           "lineup. Joe Milton ($0) threw two picks: 11.8. 95.16, 0-13 in all-play, 0-2, down seven.",
        11: "Greg (Miley) started Jared Goff over Bryce Young again and was wrong again: Goff 15.32, Young 20.2 "
            "on the bench. Two weeks running. Rome Odunze caught two touchdowns, 28.4, and it did not matter. "
            "136.82, 2-0, four straight, up five to fifth. $90 of FAAB, still untouched. Jason Myers, "
            "added Thursday, 12.7. Tom's Chris Olave ($32) caught one ball for nine yards: 2.4. He paid $10 for "
            "Will Shipley (6.06) and $4 for Ernest Jones (4.5). The Eagles, free on Wednesday, 18.9. 110.86, "
            "1.24 under the median, 0-2, still fifth at 14-12.",
        3: "Ja'Marr Chase ($63) scored 2.0 and 5.6 the last two weeks. This week: 12 catches, 172 yards, 26.2. "
           "Christian McCaffrey 22.3. The Bears, added Thursday at 2:28 pm, intercepted three: 16.6. Evan "
           "Williams, added a minute later, 8.5. 143.66, 97.1 percent, 2-0, up six to sixth. Darrius: Jaxon "
           "Smith-Njigba ($63), projected 23.41, caught two for 32: 4.2. Keenan Allen ($1) scored 19.4 on the "
           "bench. Pat Freiermuth 10.8 on the bench. Stefon Diggs started, 4.5. Travis Kelce, 5.9. $15 on the "
           "Bills: 10.12. Alvin Kamara finally sat at the right time: 1.0. 21.50 of regret, 0-2, three straight.",
        2: "Barrett, 154.52, the high score, 13-0 against the median this season. Matthew Golden 23.6, Jordan Love "
           "($2) 24.76, AJ Barner ($1 Wednesday) ran in two touchdowns at tight end, 16.1. The Packers ($2) "
           "15.26. Sonny Styles and Eddy Pineiro, both added Sunday at noon, 11.0 and 8.4. 24-2, three straight, "
           "best-lineup record 25-1. Jon played a perfect lineup and lost by 42.14, the biggest margin of the "
           "week. Pat Bryant, added Friday at 4:16 am, caught two touchdowns: 28.5. Bo Nix 22.42. And Jon still "
           "started Demetrius Knight Jr. at IDP, projected zero, scored zero. 112.38, 0.28 over the median, his "
           "second median win of 2026. 1-1. 5-21.",
    },

    "sections": {
        "awards": "Fourteen teams, fourteen awards. Greg (IR) earned the big one by finally listening.",
        "power": "Season to date. Best lineup is your record if you had started your best possible lineup "
                 "every week. The tax is the wins you left on your own bench. Greg (IR) has left nine.",
        "median": "Week 13's line was 112.10, the second-lowest of the season. Jon cleared it by 0.28 and Andrew "
                  "missed it by 0.28. Chris lost his game and got a win here. Five swept, five got swept. Right "
                  "of the line is a win.",
        "standings": "Week 13 scoring, both results, and how much of your own roster you managed to start. "
                     "Efficiency is what you scored over what your best legal lineup would have scored. Jon and "
                     "Anuj were perfect. Nathan was 80.3 percent and won.",
        "bench": "121.54 points of lineup regret, down from 194.66. Nathan leads with 28.18, most of it Cousins.",
        "faab": "Every dollar of Week 13, audited. $57 on 40 adds. The biggest bid, $15 on the Bills, scored "
                "10.12. The $1 tight end scored 16.1.",
        "money": "Auction dollars against everything each player has scored so far, started or not. Brock "
                 "Purdy: $3, 259.48 points. A.J. Brown: $45, still 18.3.",
        "studs": "The best and worst starts of Week 13 against what Yahoo expected. Justin Jefferson beat his "
                 "projection by 22.89. Jayden Daniels missed his by 19.56.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        2: "154.52, 24-2, 13-0 against the median. A $1 tight end ran in two scores. Next.",
        10: "Lost by 0.86 with Hutchinson's 10.3 on the bench. Shough's on IR. Saved by the median.",
        1: "Won by 1.56, missed the median by 0.28. Eight adds, the useful one on the bench. 1-1.",
        6: "JSN ($63) 4.2, Keenan Allen 19.4 on the bench. 0-2, three straight. Kamara benched: 1.0. Progress.",
        11: "Goff over Young, wrong again. Odunze 28.4. Four straight. Up five. $90, still sealed.",
        3: "Chase woke up: 26.2. Thursday Bears 16.6. 2-0, up six.",
        4: "Benched Cousins for 22.68, started Daniels for 0.4. 80.3 percent. 2-0. Clinched. Unbearable.",
        5: "Olave ($32) 2.4. $14 of FAAB for 10.56. 0-2, and fifth by a thread.",
        12: "Won by 0.86. Started a running back who scored on tackles. 2-0, up two.",
        14: "Finally started Coker: 1.5. Lost by 1.56. Nine wins left on the bench this year.",
        9: "Perfect lineup, 101.52, beat two teams in all-play. One was his opponent. Down five.",
        8: "Season high to league low in seven days. Started Tee Higgins, projected zero: zero. Down seven.",
        7: "Started the Sunday pickup he benched last week. Darnold: 6.28. Three straight.",
        13: "Perfect lineup, a 4:16 am pickup for 28.5, cleared the median by 0.28. Lost by 42.14.",
    },

    "awards": [
        {"title": "We Said Start Him", "emoji": "🪦",
         "winner": "The Injured Reserved",
         "line": "Benched Jalen Coker for 6.7, then 27.2. Started him: 1.5. Lost by 1.56 with 12.1 more on the "
                 "bench. Nine wins left on the bench in 2026."},
        {"title": "The Cousins File, Vol. 3", "emoji": "📁",
         "winner": "Kim Jong Nate",
         "line": "Kirk Cousins on the bench: 382 yards, 22.68. Jayden Daniels started: 0.4. Worst lineup in the "
                 "league, 80.3 percent. 2-0."},
        {"title": "Eight Adds, Wrong One Started", "emoji": "🛒",
         "winner": "Hail Mary",
         "line": "Emanuel Wilson, added Saturday: 10.7 on the bench. Swift started: 3.5. Won by 1.56, missed the "
                 "median by 0.28."},
        {"title": "Lost By The Bench", "emoji": "🤏",
         "winner": "Leo the Cleo",
         "line": "Lost by 0.86. Xavier Hutchinson scored 10.3 on the bench, Kyren Williams ($32) 2.0 in the lineup."},
        {"title": "Tackles From The Backfield", "emoji": "🧹",
         "winner": "ShakeNBake",
         "line": "Started Anthony Tyus III at running back, projected 0.12. He scored 1.5 on tackles. Won by 0.86."},
        {"title": "Unbeaten By Arithmetic", "emoji": "👑",
         "winner": "A dad",
         "line": "154.52, the high. 13-0 against the median. Best-lineup record 25-1. A $1 tight end, 16.1."},
        {"title": "Perfect, And Still Lost By 42", "emoji": "📐",
         "winner": "Fwamming Gwaggon",
         "line": "100 percent lineup, Pat Bryant (Friday, 4:16 am) 28.5, cleared the median by 0.28. Lost by 42.14."},
        {"title": "Penthouse To Basement", "emoji": "🛗",
         "winner": "Mac Daddy",
         "line": "181.76 last week, the season high. 95.16 this week, the league low. Started Tee Higgins, projected "
                 "zero: zero."},
        {"title": "The Chase Is Back", "emoji": "🧾",
         "winner": "Good Will Hunting",
         "line": "Last week Chase ($63) won an award for 2.0. This week: 12 catches, 172 yards, 26.2. Up six."},
        {"title": "Projected 23, Delivered 4", "emoji": "🫥",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Jaxon Smith-Njigba, projected 23.41: two catches, 4.2. Keenan Allen ($1) 19.4 on the bench. 0-2."},
        {"title": "Wrong Quarterback, Right Result", "emoji": "🔁",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Goff 15.32 started, Bryce Young 20.2 benched, two weeks running. Won by 25.96 anyway. Four straight."},
        {"title": "Fourteen Dollars, Ten Points", "emoji": "💸",
         "winner": "The Asshouse Always Wins",
         "line": "$10 on Will Shipley (6.06), $4 on Ernest Jones (4.5). Olave ($32) 2.4. 0-2, still fifth."},
        {"title": "Perfect Lineup, Two-Win Score", "emoji": "🥛",
         "winner": "Whole Milk 🥛",
         "line": "100 percent efficient. 101.52. Beat two teams in all-play and happened to play one of them."},
        {"title": "Benched Him For 18, Started Him For 6", "emoji": "🔄",
         "winner": "FreeGucci",
         "line": "Sam Darnold on the bench last week: 18.04. Started this week: 6.28. Lost by 5.58. Three straight."},
    ],

    # Unlocked & Loaded (newsletter.html, archived off the nav). The Rivalry Index reads `next`.
    "newsletter": {
        "intro": "Greg (IR) took our advice and it cost him 1.5 points of Coker. Nathan ignored his own bench and "
                 "won. Last regular-season week. Find your team below.",
        "next": [
            [12, 6, "Both 12-14, both one result out of the playoffs. Abhishek starts linebackers at running back. "
                    "Darrius benches Keenan Allen. Winner stays alive."],
            [1, 5, "Andrew has made 61 moves. Andrew is in. Tom is fifth and needs this one."],
            [2, 8, "24-2 against a team that went from 181.76 to 95.16 in a week. Barrett has never lost to the "
                   "median. Maclane, start someone projected above zero."],
            [3, 7, "Will is up six. Nishil is down three straight. Nishil, the Sunday pickup goes in the lineup or "
                   "on waivers, not both."],
            [4, 11, "Nathan won with an 80.3 percent lineup. Greg (Miley) has $90 and a four-game streak. Start "
                    "Cousins, Nathan. Start Young, Greg."],
            [9, 14, "Anuj plays perfect lineups that lose to the median. Greg (IR) plays whatever lineup the bench "
                    "is not. Someone starts the right receiver."],
            [10, 13, "Chris lost by 0.86. Jon is 5-21 and coming off a perfect lineup. Chris, check the bench."],
        ],
    },

    "waiver_note": (
        "Week 14 waivers process Wednesday morning. Greg (Miley) still has $90, Chris $84, Andrew $54, "
        "Darrius $44, Nishil $40, Abhishek $28. Nathan has $0 and a playoff spot. Last regular-season week: "
        "Barrett, Chris, Nathan and Andrew are in. Tom (14-12) and Greg (Miley) (13-13) hold the last two spots, "
        "Darrius and Abhishek sit one result back at 12-14, and they play each other."
    ),
}

WEEK14 = {
    "headline": "Greg Won Five Straight And Is Out. His Perfect Lineup Missed By 14 Cents.",
    "video": {
        "src": "video/2026-wk14.mp4",
        "poster": "video/2026-wk14.jpg",
        "seconds": 85,
        "title": "Week 14, narrated",
        "blurb": "Five straight wins and out on points, a perfect lineup that still missed by 14 cents, two zeros "
                 "in Chris's lineup, the final six, and the Sacco Bowl. Sound on.",
    },
    "kicker": "(The median was 121.54. Greg (Miley) scored 117.22, and his best possible lineup scored 121.40. "
              "He kept $90 of FAAB in the drawer all season. The drawer is now closed.)",
    "tldr": [
        ["🚪", "Greg (Miley) won five straight, missed the median by 4.32 and lost the 6 seed to Darrius on points. His perfect lineup: 121.40."],
        ["🔥", "Darrius scored 162.76, JSN went from 4.2 to 40.6, and 14-14 got in on 197.06 more points."],
        ["🥚", "Chris started Jahmyr Gibbs and Darren Waller. Both scored zero. He still cleared the median by 4.32. Bye."],
        ["📁", "Nathan finally started Kirk Cousins: two picks and a fumble, 6.54. Daniels scored 14.66 on the bench. 1-12 in all-play, still the 5 seed."],
        ["👑", "Barrett: 171.30, beat Maclane by 85.78, 14-0 against the median. Preseason 10th. Now the 1 seed."],
    ],
    "lede": (
        "Greg (Miley) beat Nathan by 31.96 for his fifth straight win and is out of the playoffs. The median was "
        "121.54. He scored 117.22. His bench held Bryce Young's 28.18 behind Jared Goff's 25.84, wrong for the third "
        "week running, but this time it did not matter: the best lineup he could have set scored 121.40. Fourteen "
        "cents. That made him 14-14, tied with Darrius, and Darrius has scored 197.06 more points, so Darrius is the "
        "6 seed and Greg goes into the consolation bracket with $90 of FAAB he never spent. Darrius earned it, for "
        "once: Jaxon Smith-Njigba, 4.2 last week, caught three touchdowns for 40.6, Travis Kelce added 20.5, and "
        "Abhishek went home 0-2 at 48.20 down. Chris started two players who scored zero, Jahmyr Gibbs ($73) and "
        "Darren Waller, left Cade Otton's 17.0 and Xavier Hutchinson's 13.7 on the bench again, and still cleared "
        "the median by 4.32 for the 2 seed. Nathan started Kirk Cousins after benching him for three weeks. Two "
        "interceptions, a fumble, 6.54. Barrett scored 171.30 and finished 14-0 against the median. The bracket: "
        "Andrew v Darrius, Tom v Nathan, Barrett and Chris on byes. Will, Nishil and Jon are in the Sacco Bowl."
    ),

    "games": {
        5: "Tom beat Andrew by 3.76, the closest game of the week, and Andrew had the 3.76 on his bench twice over. "
           "Anthony Richardson, his $9 Wednesday waiver, threw three touchdowns and ran for 61: 26.5 on the bench "
           "behind Caleb Williams' 17.88. Chris Rodriguez Jr. started at flex, projected zero, and scored zero, with "
           "Emanuel Wilson's 7.2 next to Richardson. Either swap wins it; both make it 149.90. Last week Wilson was "
           "the add who sat. This week it was the $9 one. Raheim Sanders, free on Friday, ran for 107 and two "
           "touchdowns, 23.7, the one pickup that started. 134.08, 12.54 over the median, "
           "1-1, the 3 seed. Tom: Chris Olave, 2.4 last week, 146 yards, 25.1. Drake London 23.6. Matt Gay for $1: "
           "16.3. Brenton Strange played tight end and recorded one tackle assist: 0.5. Khalil Shakir 17.8 on the "
           "bench. 137.84, 2-0, the 4 seed.",
        14: "Greg (IR) started Jalen Coker for the second week in a row and Coker scored 13.0. The streak of being "
            "wrong about Coker ends at three. Zay Flowers 17.8, Josh Jacobs 16.6, Kyle Monangai 15.7, the Bucs "
            "defense scored a touchdown, 14.38. Cam Ward sat on the bench again, 21.54, two points better than "
            "Brock Purdy's 19.48. 97.1 percent, 137.66, 2-0, and out anyway at 13-15. His best-lineup record is 22-6. "
            "Nine wins on his own bench, the most in the league, and the playoff line was one win away. Anuj: "
            "Jameson Williams 29.5, Quentin Johnston 23.1 on the bench, Hunter Henry started at flex for 5.8. "
            "115.42, 0-2, 19.90 of regret.",
        10: "Chris started Jahmyr Gibbs ($73) and Darren Waller. Both scored zero. His bench had Cade Otton (17.0, "
            "a tight end, which is the slot Waller was in) and Xavier Hutchinson (13.7, second week in a row). 80.4 "
            "percent, the worst lineup in the league, 30.70 of regret. Josh Allen threw four touchdowns and ran one "
            "in: 36.14. Tony Pollard 22.3, Jakobi Meyers 19.3. 125.86, 4.32 over the median, 2-0, 23-5, the 2 seed "
            "and a bye. Jon: Pat Bryant 16.9, Bo Nix 18.16, Kalif Raymond 13.94 on the bench, Demetrius Knight Jr. "
            "at IDP again, 4.5, up from zero. 99.82, 0-2, five straight, 5-23.",
        11: "Greg (Miley) won his fifth straight and lost the season by 4.32. Goff 25.84 started, Young 28.18 benched, "
            "third straight week, and the perfect lineup still came in at 121.40, fourteen cents under the median. "
            "Tetairoa McMillan 15.6, Travis Hunter 10.0 on a pick, the 49ers 13.08. Rashee Rice ($35) 4.0. 117.22, "
            "1-1, 14-14, out on points by 197.06. $90 of FAAB, eleven moves all year. Nathan started Kirk Cousins "
            "for the first time since the benchings: 266 yards, two picks, a lost fumble, 6.54. Jayden Daniels on "
            "the bench: 14.66. The Cousins file, now in four volumes, is a man who starts the wrong quarterback "
            "every single week. 85.26, 1-12 in all-play, 0-2, and the 5 seed, because last week already clinched it.",
        6: "Darrius scored 162.76 and beat Abhishek by 48.20 to steal the 6 seed. Jaxon Smith-Njigba, 4.2 last week "
           "and the subject of an award, caught 7 for 171 and three touchdowns: 40.6, the best start of Week 14. "
           "James Cook 25.2, Kelce 20.5. He spent $30 on Wednesday morning (the Browns, Nakobe Dean and Audric "
           "Estime) for 21.50, and played a 98.0 percent lineup. 14-14 with 1905.78 points, second most in the "
           "league, and luck of minus 2.54, the worst. Abhishek: Saquon Barkley 5.6, Mike Evans 2.3, Trevor "
           "Lawrence fumbled for 11.2. Carnell Tate 21.2 and Isaiah Likely 17.1 did their part. 114.56, 0-2, "
           "12-16, out.",
        7: "Nishil left his IDP slot empty and won by 58.38. Sam Darnold, benched for 18.04 in Week 12 and started for "
           "6.28 in Week 13, threw five touchdowns: 29.36. The Seahawks had six sacks, 19.52. Justice Hill 13.6. "
           "Chase Brown scored 19.0 on the bench. 139.58, 11-2 in all-play, 2-0, 9-19. Will scored 81.20, the "
           "league low, 0-13 in all-play. The Bears, last week's 16.6 Thursday pickup, 3.22. Denzel Boston 2.2, "
           "Mack Hollins 2.4, Josh Downs 3.2, while Kaelon Black (12.5) and Gunnar Helm (10.3) sat. Darius "
           "Cooper, $8 on Wednesday, 1.2 on the bench. 0-2, down seven to 13th, and these two meet again next "
           "week in the Sacco Bowl.",
        2: "Barrett beat Maclane by 85.78, the biggest margin of the week, and finished the regular season 14-0 "
           "against the median. Chuba Hubbard ($10) ran for 174 yards and three touchdowns: 40.5. Jordan Love "
           "($2) 29.28, Matthew Golden 23.6, Amon-Ra 20.2. He benched Brock Bowers (7.0) for AJ Barner, last "
           "week's $1 hero: 1.5. Did not matter. 171.30, 13-0 in all-play, 26-2. Preseason 10th, now the 1 seed. "
           "Maclane started Joe Milton at quarterback: 69 passing yards, a pick, 2.96. DeVonta Smith ($34) started "
           "and scored zero. Sione Vaki, the $12 bid, 5.4. 85.52, 0-2, two straight, 11-17.",
    },

    "sections": {
        "awards": "Fourteen teams, fourteen awards. Greg (Miley) gets the big one for losing a season by fourteen cents.",
        "power": "Final regular-season table. Best lineup is your record if you had started your best possible "
                 "lineup every week. Greg (IR) left nine wins on his bench and missed by one.",
        "median": "Week 14's line was 121.54. Chris cleared it by 4.32 and Greg (Miley) missed it by 4.32, which "
                  "ended his season. Six swept, six got swept. Right of the line is a win.",
        "standings": "Week 14 scoring, both results, and how much of your own roster you managed to start. Chris was "
                     "80.4 percent with two zeros and went 2-0.",
        "bench": "163.66 points of lineup regret, up from 121.54. Chris leads with 30.70, all of it Otton and Hutchinson.",
        "faab": "Every dollar of Week 14, audited. $73 on 28 adds. The best one, Anthony Richardson for $9, scored "
                "26.5 on the bench and cost Andrew the game.",
        "money": "Auction dollars against everything each player has scored so far, started or not. Brock Purdy: $3, "
                 "278.96 points. A.J. Brown: $45, still 18.3.",
        "studs": "The best and worst starts of Week 14 against what Yahoo expected. Chuba Hubbard beat his projection "
                 "by 22.11. Joe Milton missed his by 14.60.",
        "games": "The long version, closest game first.",
    },

    "blurbs": {
        2: "171.30, 14-0 against the median, 26-2. Preseason 10th. Bye week, earned.",
        10: "Started two zeros, benched 30.70, cleared the median anyway. 23-5. Bye.",
        6: "JSN 4.2 to 40.6. 162.76, 2-0, and in on 197 points. Worst luck in the league, best timing.",
        1: "Benched Richardson's 26.5, started a zero, lost by 3.76. Saved by the median. 3 seed.",
        5: "Won by 3.76. Olave 2.4 to 25.1. $1 kicker, 16.3. 4 seed.",
        14: "Coker scored. 2-0, 13-15, out by one win with nine on the bench all year.",
        11: "Five straight wins. Missed the median by 4.32. Perfect lineup missed by 0.14. Out. $90 unspent.",
        12: "Saquon 5.6, Evans 2.3, 0-2 by 48.20. Swept out of the race.",
        9: "Quentin Johnston 23.1 on the bench, Hunter Henry 5.8 at flex. 0-2.",
        4: "Started Cousins at last: 6.54, two picks, a fumble. 1-12 in all-play. Still the 5 seed.",
        7: "Empty IDP slot, five Darnold touchdowns, won by 58.38. Sacco Bowl next.",
        8: "Joe Milton, 69 yards. DeVonta Smith, zero. Lost by 85.78.",
        3: "81.20, 0-13 in all-play, down seven. Sacco Bowl, 12 seed.",
        13: "Five straight losses, 5-23, the 14 seed. The Sacco chair is already warm.",
    },

    "awards": [
        {"title": "Fourteen Cents From October", "emoji": "🚪",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Five straight wins. Missed the median by 4.32. Perfect lineup would have scored 121.40, 0.14 short. "
                 "Out on points by 197.06 with $90 of FAAB unspent."},
        {"title": "From Award To Award", "emoji": "🎢",
         "winner": "Bend The Knee 🐲🔥",
         "line": "Last week JSN won an award for 4.2. This week: three touchdowns, 40.6. 162.76, 2-0, the 6 seed."},
        {"title": "Two Goose Eggs And A Bye", "emoji": "🥚",
         "winner": "Leo the Cleo",
         "line": "Started Jahmyr Gibbs ($73) and Darren Waller: 0 and 0. Benched 30.70. Cleared the median by 4.32."},
        {"title": "The Cousins File, Vol. 4", "emoji": "📁",
         "winner": "Kim Jong Nate",
         "line": "Benched him for 22.68 last week. Started him this week: two picks, a fumble, 6.54. Daniels 14.66 on the bench."},
        {"title": "The $9 Spectator", "emoji": "🎟️",
         "winner": "Hail Mary",
         "line": "Anthony Richardson, $9 on Wednesday: 26.5 on the bench. Started a projected zero at flex: zero. Lost by 3.76."},
        {"title": "Fourteen And Oh", "emoji": "👑",
         "winner": "A dad",
         "line": "171.30, won by 85.78. Never lost to the median all season. Preseason 10th, now the 1 seed."},
        {"title": "Olave's Apology", "emoji": "💌",
         "winner": "The Asshouse Always Wins",
         "line": "Chris Olave, 2.4 last week, 146 yards and 25.1. Matt Gay for $1: 16.3. Won by 3.76."},
        {"title": "Right About Coker, Too Late", "emoji": "⏰",
         "winner": "The Injured Reserved",
         "line": "Coker started and scored 13.0. 2-0, 13-15, out by a single win. Best-lineup record 22-6."},
        {"title": "Eliminated At Home", "emoji": "🧳",
         "winner": "ShakeNBake",
         "line": "Needed the win. Saquon 5.6, Mike Evans 2.3, Lawrence lost a fumble. 0-2 by 48.20."},
        {"title": "The Bench Outscored The Flex", "emoji": "🪑",
         "winner": "Whole Milk 🥛",
         "line": "Quentin Johnston, 23.1 on the bench. Hunter Henry, a tight end at flex, 5.8. 0-2."},
        {"title": "Ten Men, Fifty-Eight Points", "emoji": "🫙",
         "winner": "FreeGucci",
         "line": "Left the IDP slot empty. Darnold threw five touchdowns. Won by 58.38."},
        {"title": "Sixty-Nine Yards", "emoji": "🧯",
         "winner": "Mac Daddy",
         "line": "Joe Milton: 69 passing yards, a pick, 2.96. DeVonta Smith ($34): zero. Lost by 85.78."},
        {"title": "Zero And Thirteen", "emoji": "🧊",
         "winner": "Good Will Hunting",
         "line": "81.20, lowest in the league, beat nobody in all-play. 18.20 of regret. Sacco Bowl, 12 seed."},
        {"title": "Knight Watch", "emoji": "🔦",
         "winner": "Fwamming Gwaggon",
         "line": "Started Demetrius Knight Jr. at IDP again. Zero last week, 4.5 this week. Five straight losses."},
    ],

    # Unlocked & Loaded (newsletter.html, archived off the nav). The Rivalry Index reads `next`.
    "newsletter": {
        "intro": "Six teams left, two on byes, three in the Sacco Bowl. Greg (Miley) went 5-0 down the stretch and "
                 "is in the consolation bracket. Find your team below.",
        "next": [
            [1, 6, "Playoffs, 3 v 6. Andrew benched $9 of Richardson and lost by 3.76. Darrius has the worst luck "
                   "in the league and just scored 162.76. Andrew, start the quarterback you paid for."],
            [5, 4, "Playoffs, 4 v 5. Tom is 2-0 with a $1 kicker. Nathan has started the wrong quarterback four "
                   "weeks running. There are only two to choose from."],
            [12, 3, "Consolation. Abhishek got swept out. Will scored 81.20 and has a Sacco game the same week."],
            [8, 9, "Consolation. Maclane's quarterback threw for 69. Anuj benched 23.1. Somebody wins a bracket nobody remembers."],
            [3, 7, "Sacco Bowl, 12 v 13. Lower score is the loser, and the loser meets Jon over Weeks 16 and 17."],
        ],
    },

    "waiver_note": (
        "Week 15 waivers process Wednesday morning. Greg (Miley) has $90 and nothing left to spend it on. Chris "
        "has $84 and a bye. Andrew $45, Nishil $40, Abhishek $26, Darrius $14. Tom has $4, Nathan $0. Bracket: "
        "Barrett and Chris wait, Andrew plays Darrius, Tom plays Nathan. Sacco Bowl: Will v Nishil, loser takes "
        "on Jon over two weeks."
    ),
}

WEEK15 = {
    "headline": "Tom Benched 41.34 Points And Won A Playoff Game. Nathan Made It Possible.",
    "video": {
        "src": "video/2026-wk15.mp4",
        "poster": "video/2026-wk15.jpg",
        "seconds": 73,
        "title": "Week 15, narrated",
        "blurb": "The first playoff week: Tom wins with the 11th best score, Andrew picks the wrong quarterback by "
                 "a hundredth of a point, Nathan finally benches Cousins, and Will draws Jon in the Sacco. Sound on.",
    },
    "kicker": "(The Asshouse scored 95.42, 11th of 14, 3-10 in all-play. Kim Jong Nate scored 86.98, 14th of 14, "
              "0-13. One of them had to advance. Next up for Tom: Barrett, who scored 158.54 on a bye.)",
    "tldr": [
        ["🗑️", "Tom started Drake London (zero) and Mahomes (6.46) over Stafford (15.0), benched Shakir's 23.5 again, left 41.34 on the bench, and won by 8.44."],
        ["🔄", "Andrew swapped quarterbacks after last week. Richardson started (16.4), Caleb Williams sat (32.04). Their projections were 0.01 apart. Won by 37.42 anyway."],
        ["📁", "Nathan benched Kirk Cousins at last. Cousins threw three touchdowns on the bench, 20.78. Daniels 15.78. The week low, 86.98, and out."],
        ["🐉", "Darrius scored the second most points in the league this season and went out in round one: $1 Baker Mayfield, two picks, 5.88."],
        ["🚽", "Will beat Abhishek in the consolation and lost the Sacco play-in to Nishil by 24.14. Two weeks with Jon. Lower total takes the Sacco."],
    ],
    "lede": (
        "The first round of the playoffs was decided by the two worst lineups in it. Tom started Drake London, "
        "projected 14.15, who scored zero. He started Patrick Mahomes (6.46) over Matthew Stafford, his own $1 "
        "Wednesday waiver, who scored 15.0 on the bench, and he benched Khalil Shakir for the second week running: "
        "23.5. 41.34 points of regret, 69.8 percent of his own roster, the 11th score of the week. It was enough, "
        "because Nathan scored 86.98, the lowest in the league, after finally benching Kirk Cousins the week Cousins "
        "threw three touchdowns. Tom wins by 8.44 and gets Barrett, who did not have to play and scored 158.54 "
        "anyway. Andrew fixed last week's quarterback mistake by making the opposite one: Anthony Richardson "
        "started (16.4) and Caleb Williams sat (32.04), two players Yahoo had projected 0.01 apart. He still beat "
        "Darrius by 37.42, the biggest margin of the week, because Darrius picked up Baker Mayfield for $1 and "
        "started him over C.J. Stroud: two interceptions, 5.88. Andrew plays Chris next. In the Sacco play-in "
        "Nishil outscored Will 123.68 to 99.54, so Will meets Jon over the next two weeks, lower total takes it."
    ),

    "games": {
        5: "Tom beat Nathan by 8.44 with the 11th best score of the week, 95.42, and 41.34 points on his bench. "
           "Drake London ($45) started and scored zero. Patrick Mahomes started over Matthew Stafford, the $1 "
           "quarterback Tom bought on Wednesday: 6.46 to 15.0. Khalil Shakir sat for the second week running and "
           "caught a touchdown: 23.5. His best lineup was 136.76. What he did play: Chris Olave 18.9, Tommy Tremble, "
           "free on Thursday, 14.0 at tight end, the Jets defense, $1, 14.26. 69.8 percent, the second worst "
           "lineup of the week, 3-10 in all-play, and into the semifinal. Nathan followed the projection, started "
           "Jayden Daniels and benched Kirk Cousins, and Cousins threw three touchdowns: 20.78 on the bench, "
           "Daniels 15.78. Jacory Croskey-Merritt 1.4, CeeDee Lamb ($52) 3.1, Bam Knight, a Sunday morning free agent, "
           "2.9 at running back. 86.98, the week low, 0-13. His best possible lineup was 93.08 and loses too.",
        1: "Andrew beat Darrius by 37.42, the biggest margin of the week, and picked the wrong quarterback again. "
           "Last week he benched Anthony Richardson's 26.5 for Caleb Williams. This week Yahoo projected Richardson "
           "18.88 and Williams 18.87, Andrew went with the extra hundredth, and Williams threw for 391 yards on "
           "the bench: 32.04. Richardson 16.4. Sean Tucker, the $39 waiver, ran for two touchdowns: 21.3. Harold "
           "Fannin 16.9, Luther Burden 18.2. Spencer Shrader, the $3 kicker, 2.0. 130.82 with 26.10 left on the "
           "bench, and into the semifinal against Chris. Darrius: Baker Mayfield, $1 on Wednesday, started over "
           "C.J. Stroud and threw two picks, 5.88. Stroud 10.9 on the bench, next to Audric Estime's 20.3. Jaxon "
           "Smith-Njigba went from 40.6 to 15.0. Drew Stevens, a kicker Yahoo projected for zero, started: 3.0. "
           "93.40, 2-11 in all-play, and out with 1905.78 points, second most in the league.",
        8: "Maclane beat Anuj by 18.66 in the consolation bracket. Joe Milton, 69 passing yards last week, threw "
           "for 235 and ran one in: 22.8. Tee Higgins 18.6, DeVonta Smith, zero last week, 17.9. The Lions defense "
           "had seven sacks on his bench, 22.22, while the Commanders scored 15.0. Cameron Dicker 1.0. 122.92, "
           "94.4 percent. Anuj: Dak Prescott ran for three touchdowns, 28.04, and Fernando Mendoza scored 28.96 on "
           "the bench. Last week Hunter Henry started at flex for 5.8. This week Henry sat for 12.5 and Mike "
           "Gesicki started at flex: zero. 104.26.",
        3: "Will beat Abhishek by 10.16 in the consolation bracket and lost the week that mattered. Christian "
           "McCaffrey 25.7, Ja'Marr Chase 24.6, and nine other starters for 49.24. Dalton Kincaid 1.1, Josh Downs "
           "1.46, Denzel Boston 2.1, Gunnar Helm 13.6 on the bench. 99.54, which lost the Sacco play-in to Nishil's "
           "123.68. Abhishek started Trevor Lawrence, projected for zero, and he scored zero; there was no other "
           "quarterback on the roster. Jordan Addison 20.1 and Kyle Pitts 14.7 on the bench, Carnell Tate 3.6 and "
           "Isaiah Likely 3.0 in the lineup. 89.38, 68.8 percent, the worst lineup of the week, 40.62 of regret. "
           "His best lineup scored 130.00 and wins this game easily.",
    },

    "sections": {
        "awards": "Fourteen teams, fourteen awards, six of them for teams that did not play anybody.",
        "power": "Records and points froze after Week 14, as they do on Yahoo. This table now moves on form alone, so "
                 "a bye week with 158.54 counts and a playoff win with 95.42 barely does.",
        "standings": "Week 15 scoring, the result (bye if you had no game), and how much of your own roster you "
                     "started. The median is a reference line now; nobody plays it in the playoffs.",
        "bench": "281.30 points of lineup regret, up from 163.66. Tom leads with 41.34 and won. Abhishek is second "
                 "with 40.62 and lost.",
        "faab": "Every dollar of Week 15, audited. $55 on 18 adds. Sean Tucker, $39 to Andrew, started and scored "
                "21.3. Matthew Stafford, $1 to Tom, scored 15.0 on the bench.",
        "money": "Auction dollars against everything each player has scored so far. Jordan Love, $2: 295.78 points "
                 "and the 1 seed's quarterback. De'Von Achane, $48: 21.1.",
        "studs": "The best and worst starts of Week 15 against what Yahoo expected. Tetairoa McMillan beat his "
                 "projection by 20.27 for a team on a bye. Drake London missed his by all 14.15.",
        "games": "Four games, closest first: two quarterfinals and two consolation games. Barrett, Chris, both "
                 "Gregs, Nishil and Jon had byes.",
    },

    "blurbs": {
        2: "Bye week, 158.54, 13-0 in all-play. The best score of the week was not in a game.",
        10: "Waller and Meyers, zero and zero. 143.32 on a bye anyway. Andrew next.",
        1: "Picked the wrong quarterback by 0.01 and won by 37.42. Semifinal.",
        6: "Second most points in the league, out in round one. $1 Baker: 5.88.",
        11: "Goff 6.58, Young 30.5 on the bench, fourth week running. 143.84 in the consolation.",
        14: "97.3 percent, 136.20, the most efficient lineup of the week, for a consolation bye.",
        5: "London zero, Mahomes 6.46, 41.34 on the bench. Won. Barrett next.",
        8: "Milton 22.8, Lions 22.22 on the bench. Won the consolation game by 18.66.",
        4: "Benched Cousins the week he threw three touchdowns. 86.98, the week low. Out.",
        9: "Mendoza 28.96 on the bench, Gesicki zero at flex. Lost by 18.66.",
        3: "Won the consolation game, lost the Sacco play-in. Two weeks with Jon.",
        12: "Started a projected-zero quarterback with no backup. 68.8 percent. Lost to Will.",
        7: "123.68, out of the Sacco by 24.14. DJ Moore 28.3. Free.",
        13: "Preseason No. 1, now in the Sacco final. Will, Weeks 16 and 17.",
    },

    "awards": [
        {"title": "The 69.8 Percent Solution", "emoji": "🗑️",
         "winner": "The Asshouse Always Wins",
         "line": "Drake London ($45): zero. Mahomes 6.46 with Stafford's 15.0 on the bench. Shakir 23.5 on the "
                 "bench again. 41.34 of regret, 11th score of the week. Won by 8.44."},
        {"title": "One Hundredth Of A Point", "emoji": "🔄",
         "winner": "Hail Mary",
         "line": "Richardson projected 18.88, Caleb Williams 18.87. Started Richardson: 16.4. Williams on the "
                 "bench: 32.04. Won by 37.42 anyway."},
        {"title": "The Cousins File, Vol. 5", "emoji": "📁",
         "winner": "Kim Jong Nate",
         "line": "Benched him at last. Three touchdowns, 20.78, on the bench. Daniels 15.78. 86.98, the week low. "
                 "His best lineup lost too."},
        {"title": "A Dollar Of Baker", "emoji": "🐉",
         "winner": "Bend The Knee 🐲🔥",
         "line": "$1 for Baker Mayfield, started over Stroud: two picks, 5.88. Kicker projected for zero: 3.0. "
                 "Out with 1905.78 points."},
        {"title": "Best Score, No Game", "emoji": "🛋️",
         "winner": "A dad",
         "line": "158.54 on a bye. 13-0 in all-play. Sonny Styles, a linebacker, scored 22.0. Tom is next."},
        {"title": "Two Goose Eggs, The Sequel", "emoji": "🥚",
         "winner": "Leo the Cleo",
         "line": "Darren Waller started again, projected zero, scored zero. Jakobi Meyers: zero. Ayomanor 16.0 "
                 "on the bench. 143.32 on a bye."},
        {"title": "Goff, Week Four", "emoji": "🔁",
         "winner": "Miley 💨LEO 5K Speedo Fan Club",
         "line": "Jared Goff started: 6.58. Bryce Young on the bench: 30.5. Fourth straight week. Second best "
                 "score in the league, in the consolation bracket."},
        {"title": "Perfect, Pointless", "emoji": "🎯",
         "winner": "The Injured Reserved",
         "line": "97.3 percent, 136.20, the cleanest lineup of the week. Consolation bye. Coker back to 3.3."},
        {"title": "Quarterback: None", "emoji": "🕳️",
         "winner": "ShakeNBake",
         "line": "Started Trevor Lawrence, projected zero: zero. No other quarterback on the roster. Addison 20.1 "
                 "on the bench. Lost to Will by 10.16."},
        {"title": "Tight End At Flex, Part Two", "emoji": "🪑",
         "winner": "Whole Milk 🥛",
         "line": "Last week Hunter Henry at flex: 5.8. This week Henry on the bench, 12.5, and Mike Gesicki at "
                 "flex: zero. Mendoza 28.96 on the bench too."},
        {"title": "Paroled", "emoji": "🗝️",
         "winner": "FreeGucci",
         "line": "123.68 to Will's 99.54 in the Sacco play-in. DJ Moore 28.3. Nishil walks."},
        {"title": "The Lions Watched", "emoji": "🦁",
         "winner": "Mac Daddy",
         "line": "Lions defense on the bench: seven sacks, 22.22. Joe Milton, 2.96 last week, 22.8. Won by 18.66."},
        {"title": "Won A Game, Lost The Week", "emoji": "🚽",
         "winner": "Good Will Hunting",
         "line": "Beat Abhishek by 10.16. Lost the Sacco play-in by 24.14. Jon, Weeks 16 and 17."},
        {"title": "The Model's Favourite", "emoji": "📉",
         "winner": "Fwamming Gwaggon",
         "line": "Preseason No. 1 in the draft model. 5-23. 95.44 on a bye. Now in the Sacco final."},
    ],

    "newsletter": {
        "intro": "Four teams left. Tom won a playoff game with 41.34 on his bench. Will lost a Sacco game he never "
                 "saw. Find your team below.",
        "next": [
            [2, 5, "Semifinal, 1 v 4. Barrett scored 158.54 on a bye. Tom scored 95.42 in a playoff game. Yahoo has it 144.10 to 129.53."],
            [10, 1, "Semifinal, 2 v 3. Chris starts zeros at tight end. Andrew starts the wrong quarterback. Yahoo: 128.18 to 122.15."],
            [12, 9, "Consolation. Abhishek needs a quarterback. Anuj has two good ones and plays one."],
            [3, 14, "Consolation, and the first half of Will's Sacco. Greg (IR) set the most efficient lineup in the league for nothing."],
            [4, 6, "Consolation. Two quarterfinal losers. Nathan and Darrius, the wrong quarterbacks bowl."],
            [8, 11, "Consolation. Greg (Miley) has started Goff over Young four weeks running. Maclane has the Lions on the bench."],
            [13, 3, "Sacco Bowl, Weeks 16 and 17. Jon v Will, two-week total. Lower total takes the Sacco."],
        ],
    },

    "waiver_note": (
        "Week 16 waivers process Wednesday morning. Chris has $84, Barrett $12, Darrius $10, Andrew $3, Tom $1; "
        "every team outside the bracket was set to $0. Semifinals: Barrett v Tom, Chris v Andrew. Sacco: Will v "
        "Jon over two weeks."
    ),
}

NOTES = {1: WEEK1, 2: WEEK2, 3: WEEK3, 4: WEEK4, 5: WEEK5, 6: WEEK6, 7: WEEK7, 8: WEEK8, 9: WEEK9,
         10: WEEK10, 11: WEEK11, 12: WEEK12, 13: WEEK13, 14: WEEK14, 15: WEEK15}
