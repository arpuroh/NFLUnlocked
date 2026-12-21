# NFL Unlocked

Static site for a 14-team Yahoo fantasy football league. Live at **nflunlocked.com**
(Vercel, git-connected to `main` — push to `main` and it is live in ~30s).

No build step. No framework. Plain HTML + one CSS file per feature + vanilla JS.
Do not introduce a bundler, a framework, or a package.json without being asked.

## Layout

| Path | What it is |
|---|---|
| `index.html` | This Week. Before any real score exists it is the **season opener** (`opener.js` + `opener.css`): Week 1 matchups with win probability, Monte Carlo playoff odds, live polls, season preview. Once `data/current.json` says a week is `final`, **`home-week.js`** owns the page instead |
| `week.html` + `week.js` + `week.css` | **The weekly recap.** Opens on the latest week; `week.html?w=<n>` (or the dropdown in the hero) shows any past week. Reads `data/weeks.json` + `data/week<n>.json`: awards, season power rankings with a one-line roast per team, the median, lineups, bench crimes, the FAAB audit, draft money season to date, studs and duds, the seven games |
| `rankings.html` `scoreboard.html` `team.html` `feed.html` | league pages (`team.html?t=<team_key>`) |
| `hall.html` `trophy.html` | Hall of Shame, Trophy Room |
| `roast.html` + `roast.js` + `roast.css` | Roast Roulette, incl. the suggestion box |
| `draft.html` + `draft.js` + `draft.css` | Draft Central: auction ledger, grades, preseason rankings. Three states from data alone: pending / complete / graded |
| `trades.html` + `trades.js` + `trades.css` | Trade Court: every trade since 2011 re-scored. Robberies, trader rankings, title trades, veto files, rentals, filterable archive (`#m=<manager key>` deep-links a manager) |
| `injuries.html` + `injuries.js` + `injuries.css` | **The Injury Index**: every game a rostered player missed hurt, charged to whoever held him that week. The Injury Bill = starter points left on the table: each week, best projected lineup with the hurt players available minus best lineup without them (hurt bench players cost nothing). Values are projections only (preseason projection blended with Yahoo weekly projections). Dead money (draft $ × games missed, traded players carry their price) is the secondary view. `#t-<team_id>` opens a team |
| `race.html` + `race.js` + `race.css` | **The Playoff Race** (final regular-season week). Reads `data/race.json` from `scripts/build_race.py`: exact clinch status from every way the week can land, playoff/seed/title/Sacco odds (Monte Carlo), the games ranked by how much they swing the bubble, lineup alerts, both lineups per game. Inputs: `data/current.json` + `data/weeks/<season>-wk<NN>-preview.json` (pairings, Yahoo projections and lineups scraped from the week's matchup pages). Scenario prose lives in `scripts/race_notes.py` with a CHECK per sentence; a stale sentence stops the build |
| `playoffs.html` + `playoffs.js` + `playoffs.css` | **The Playoffs** (weeks 15-17; replaced the Playoff Race in the nav, which stays off-nav). Reads `data/bracket.json` from `scripts/build_playoffs.py`: how the bracket works, the bracket with Yahoo projections and lineup holes, title odds from 100k simulated brackets, case for/against each seed, the season in review, winners and losers, final power rankings vs the preseason model, season records, the Sacco Bowl. Inputs: `current.json`, `week<last>.json`, `trophy.json`, `rivalries.json`, `data/weeks/<season>-wk15-preview.json`. Prose in `scripts/playoff_notes.py` with CHECKs; a stale sentence stops the build. Loads `race.css` for shared game/table styles. After each playoff week, update the preview/results and prose, then rebuild |
| `rivalries.html` + `rivalries.js` + `rivalries.css` | **The Rivalry Index**: every head-to-head game since 2011 by manager (renames merged, median games and consolation games left out). Hottest rivalries ranked by heat, the active-manager grid, a head-to-head finder (`#vs=Andrew,Barrett`), who owns whom, series records, manager files, this week's grudge matches |
| `app.js` `styles.css` | shared shell: masthead, nav, formatting helpers |
| `data/*.json` | all content. `league.json` is machine-written; the rest are hand-authored |
| `scripts/fetch_yahoo.py` | Actions cron → rewrites `data/league.json` |
| `scripts/build_week.py` | every week's box scores + pairings + transactions + draft + projections → `data/week<n>.json` for each week, `data/weeks.json`, `data/current.json`. Prose lives in `scripts/week_notes.py`, keyed by week |
| `scripts/build_share.py` | `data/weeks.json` + `data/week<n>.json` → `og/week<NN>.png` (1200×630 link-preview card) and `w/<n>.html` (that week's og tags, forwards to `week?w=<n>`). The recap's Share button copies `/w/<n>`. Needs `pip install pillow fonttools brotli`; draws with `fonts/archivo-var.woff2` |
| `scripts/generate_roasts.py` | Claude API → weekly roast headline |
| `scripts/fetch_schedule.py` | league home page → `data/schedule.json`. Yahoo only shows logged-out visitors the **current** week, so re-run this every Tuesday |
| `scripts/fetch_draft.py` | public Yahoo draft-results page → `data/draft.json` (no OAuth; the league is public). `--fixture` rebuilds `data/draft_2025.json` from `data/draft_2025.txt` |
| `scripts/project_draft.py` | Sleeper 2026 projections re-scored under this league's rules → `data/projections.json`. **This is what the power rankings are built on.** `--refresh` re-downloads the feed |
| `scripts/build_trades.py` | `data/trades_yahoo.json` (scraped) + nflverse weekly stats → `data/trades.json`. Prose lives in `scripts/trade_notes.py` |
| `scripts/build_injuries.py` | weekly box scores + transactions + draft + nflverse injury report / roster status / snap counts → `data/injuries.json`. Re-run after each weekly scrape; the daily cron also runs it with `--refresh` so the ward stays current. Writes nothing when only the timestamp would change |
| `scripts/build_rivalries.py` | `data/rivalries_yahoo.json` (2011–2025 matchups, scraped once from `/<year>/f1/<league_id>?matchup_week=<w>&module=matchups`, which returns JSON to a plain logged-in `fetch`) + `data/ledger.json` (team name → manager) + this season's box scores → `data/rivalries.json`. The daily cron re-runs it. After a season ends, scrape that year into the raw file once |
| `scripts/generate_draft_grades.py` | `data/draft.json` → `data/draft_grades.json` via the Claude API. Grades live apart from the ledger so a re-scrape never clobbers the writing |
| `.github/workflows/draft.yml` | polls the draft page every 15 min on draft night; `workflow_dispatch` any time |
| `.github/workflows/update.yml` | the cron |

Each page is a thin shell: `<header class="masthead">` + `<main id="app">`, filled in by JS
that fetches from `data/`. Follow that pattern for new pages rather than writing static markup.

**Adding a page:** add one row to `NAV` in `app.js` (that single list drives the desktop masthead
and the phone tab bar; give it a phone label), and copy the two Vercel Analytics `<script>` lines
before `</body>`. `scripts/check_site.py` enforces both and runs on every push
(`.github/workflows/site-check.yml`). The masthead never scrolls: links that do not fit move into
a "More" menu (`fitNav()` in app.js), and the current page always stays in the bar.

## Design system — non-negotiable

Modernist sports tabloid. Archivo (self-hosted in `fonts/`, **never** add a Google Fonts link),
compressed at newspaper scale, hard 2px rules, **zero border radius anywhere**.

```
ink #201E1D   ink-2 #444141   gray #605D5D    gray-mid #7D7979
gray-soft #9B9797   gray-faint #BAB6B6   rule #D7D3D3
fill #EAE9E9   paper #F3F2F2   page #EFEDE8
red #EC3013   red-bright (on dark only) #FF563C   red-deep #AE1800
```

Dark blocks are reserved for "something is happening": the roast hero, the stat-bug strip,
the live scoreboard, the roast callout on team pages, the suggestion box. Do not make a
section dark just for variety.

Form controls on dark: `#2B2928` fill, `#4A4645` 2px border, red-bright focus ring,
and **16px font on phones** so iOS does not zoom on focus. `.rr-form` in `roast.css` is
the reference implementation.

## Roast tone

Full savage, but **fantasy decisions only** — drafts, trades, lineups, waiver crimes.
Never anybody's real life, job, family or appearance. This applies to generated roasts,
to `data/roasts.json`, and to anything promoted out of the suggestion box.

## Suggestion box → Supabase

`roast.js` posts to Supabase project `nfl-unlocked` (`zajaumqfompslmgoohxv`).
The `sb_publishable_…` key in the source is **meant to be public**. Safety lives in the
database, not the key: `anon` has INSERT on four columns only (`target_key`, `target_name`,
`joke`, `author`) — no SELECT, no UPDATE, no DELETE, and `status` is not grantable so nobody
can approve their own line. A BEFORE INSERT trigger rejects a 21st row in any minute and
exact duplicate jokes inside 10 minutes.

Read submissions in the Supabase dashboard → table `roast_suggestions`. Promoting an
approved line into `data/roasts.json` is currently manual.

**If you add another shared-state feature (reactions, votes), copy this pattern:**
column-level GRANT + RLS insert-only + a trigger, and `revoke execute` on the trigger
function or the security advisor flags it as a callable RPC.

`poll_votes` is the second one. Same shape, plus one trick worth stealing: `anon` has no
UPDATE, so re-voting works by inserting again and reading through the `poll_results` view,
which is `security_invoker = false` and does `distinct on (poll_id, voter) … order by
created_at desc`. Last row per voter wins. Raw `poll_votes` reads 401 for anon; only the
aggregate view is public. Poll ids are checked against a list in the table constraint, so
adding a poll to `data/season.json` also needs that constraint widened.

## Known broken — do not assume these work

1. **`update.yml` never generates roasts.** It runs `fetch_yahoo.py` only;
   `generate_roasts.py` has its own `main()` and is never invoked, so the marquee headline
   freezes while scores keep moving. Needs a second step plus an `ANTHROPIC_API_KEY` secret.
2. **There is no Yahoo API access, and there is not going to be.** Yahoo declined the
   Fantasy Sports API permission on the developer app, so `fetch_yahoo.py`'s OAuth path
   refreshes its token fine and then 403s every Fantasy call ("This application is not
   authorized to perform this action"). Scraping the public pages is the only route in.
   Do not spend time re-auth'ing, rotating keys, or re-reading the OAuth docs — the
   answer is no. Practical consequences to design around:
   - `scrape_league()` hardcodes `"week": 0` on every matchup, so recent-form rankings
     are meaningless and the roast generator fires once, ever.
   - `data/league.json` showing `league_key: "scrape.l.675504"` is the tell that the
     scrape path produced it, which is now the normal state, not a failure.
   - Only the **current** week is visible to a logged-out visitor. Anything needing a
     full schedule has to model it (see the season opener) or wait for the week to arrive.

## The weekly recap

`week.html` is the Monday page. It opens on the latest week and keeps every past week one
dropdown away. The whole job, every Monday:

1. **Scrape the box scores** from a logged-in Chrome (no API; a logged-out visitor sees only
   the current week). Load `/f1/675504/matchup?week=<n>&mid1=<id>` **in a same-origin hidden
   iframe** (a plain `fetch()` returns a 92-byte shell), wait ~4.5 s, read `contentDocument`.
   Each page carries both teams of the real matchup; read the two team ids from the header's
   `/f1/675504/<id>` links in order. Skip any team already seen and seven loads cover the league.
   - The starter table is **15 columns in a top-level tab, 11 in an iframe** (the FantasyPros
     extension injects two). Detect the cell count.
   - Yahoo always renders **"My Team" (12, ShakeNBake) on the left** whatever `mid1` says.
     Read ids from the header, never from the URL.
   - Rate limit: about 40 heavy loads in a burst, then "Request denied" for ~10 min.
   Save `data/weeks/<season>-wk<NN>-rosters.json` keyed by team id
   (`{team_id, total, starters[], bench[]}`) and add the week's pairs to
   `data/weeks/<season>-pairings.json`.
2. **Scrape the adds** from `/f1/675504/transactions?transactionsfilter=add` (and `&count=25`
   for the next page) into `data/weeks/<season>-transactions.json`, each with the fantasy
   `week` it belongs to (Tuesday through Monday). Bids must reconcile to every team's
   `faab_balance` in `league.json` to the dollar.
3. **Write** the week's prose as `WEEK<n>` in `scripts/week_notes.py` and add it to `NOTES`.
   Game notes are keyed by the **winning team id as an int**; `blurbs` (one line per team for
   the power rankings) by team id as an int. Never write "won this week" about a 1-1.
4. **Build**: `python3 scripts/build_week.py`, then `python3 scripts/build_share.py` for the week's share card. It rebuilds **every** week on file (season
   context has to accumulate in order), re-solves each roster's best legal lineup, and then
   **tests itself**: cumulative records and points must equal `league.json` exactly, or it
   prints the mismatch. A mismatch after a week that used to match is almost always a Yahoo
   **stat correction** to an earlier week: Week 1 2026 had one (Roquan Smith +1 tackle, Good
   Will Hunting 93.10 → 94.10). Re-scrape that team's old page and patch the raw file.
5. **Ship** through the GitHub upload flow, one commit per directory.

What the build derives, so the prose can lean on it: the median game, all-play, luck (head to
head only), lineup efficiency and bench regret, **the best-lineup record** (what each team would
be if it had started its best legal lineup every week, everyone else as played, with the median
recomputed) and the **lineup tax** (wins left on the bench), power rankings with movement from
last week (from the draft model in Week 1), draft money season to date, and the FAAB audit
(every add, what it cost, what the player did that same week and whether he was started).

A past week's page never changes its snapshot fields: `moves` is a live Yahoo counter, so an
old week keeps the number it shipped with, while `faab_left` is recomputed from transactions.

### ⭐ THE MEDIAN GAME — two games a week

This league plays a **median game**. Every team plays its head-to-head matchup *and* the
league median score, so a weekly record is **2-0, 1-1 or 0-2, never 1-0**. With fourteen
teams the median sits between the 7th and 8th scores, nobody can tie it, and the two teams
that set it are the two it decides. Week 1: median 117.91, Kim Jong Nate cleared it by 0.53
and Fwamming Gwaggon (the 8th score) missed it by 0.53.

The scraped records in `league.json` are **correct** — they look doubled and are not. If a
weekly build produces 1-0/0-1 records, it has dropped the median game; check that against
`league.json` before "fixing" anything, because the median rule reproduces all fourteen
scraped records exactly and that is the test.

Consequences baked into `build_week.py`: the record component of the power ranking is
`wins / 2`, and **luck is measured on the head-to-head only** — the median game is decided
by your own score and nothing else, so half of this league's weekly schedule luck does not
exist. `week<n>.json` carries a `median` block (the line, who it saved, who it sunk, the
sweeps, and the two teams straddling it) that drives the Median section on the recap.

### `data/current.json` is the in-season source of truth

`build_week.py` also writes `data/current.json`, and **`NU.load()` in `app.js` merges it over
`league.json` on every page**. That is what fixes the scrape's damage in one place: the scrape
ships an empty matchup list and hardcodes `"week": 0`, so without this the scoreboard is blank,
`rankings.html` falls through to last season's final table and every page reads "Offseason".
Records are the exception — those the scrape gets right (see the median game above), and
`current.json` re-derives the same 2-0/1-1/0-2 from the box scores. `offseason.js`
and `nav-trophy.js` check the same file before taking over. Delete `current.json` and the site
reverts to exactly its old behaviour.

## Power rankings: projected points, not dollars

`scripts/project_draft.py` is the model. It pulls Sleeper's public 2026 season projections
(no key needed), re-scores every stat line under this league's actual rules (half PPR, 4-point
passing TDs, kickers paid 1 pt per 10 yards of made FGs, IDP paid on tackles), fits each roster's
best legal lineup, and computes expected points per week. Two rules keep it honest:

1. **Every slot is floored at the waiver wire.** Undrafted players are the free-agent pool, so a
   missing kicker or a starter worse than what is sitting unowned costs nothing. Nobody is
   penalized for a slot they can fill on Tuesday.
2. **Starters miss weeks.** Byes plus position-specific injury rates decide how often, and the
   best bench player at that position covers. That is exactly what depth is worth, no more.

Never rank on money spent. Earlier versions did and were wrong twice: dollar-based ranking had
Hail Mary 14th (projections: 3rd) and Leo the Cleo 12th (projections: 2nd).

## Draft data

`data/draft.json` is machine-written (never hand-edit); `data/draft_grades.json` is the writing,
keyed by team name exactly as Yahoo spells it. `draft.js` carries the team → manager map
(`MANAGERS`) because the public page has team names only; update it when a team renames.
The offseason home page (`offseason.js`) swaps its hero to the draft grades once
`draft.json.status === "complete"`, and links the draft-night stat cell to `draft.html` before that.
Draft time lives in two places: `offseason.js` and `draft.js` (`DRAFT_AT`), both 2026-09-08T23:00Z.

## Trade Court

`scripts/build_trades.py` is the whole pipeline; `data/trades.json` is machine-written.
- **Source of trades:** `data/trades_yahoo.json`, scraped from each season's
  `/<year>/f1/<league_id>/transactions?transactionsfilter=trade` (league ids are in
  `data/trophy.json`). Yahoo serves those pages only to a real browser session, and it
  rate-limits hard: roughly 40 page loads in a burst and every page answers "Request denied"
  for about ten minutes. Scrape through Chrome, gently, once a season ends. Vetoed trades show
  as "Vetoed Trade to" rows and are kept.
- **Value** = points after the deal through the fantasy final, minus that season's waiver-line
  ppg at the position, floored at zero per player. Each season uses its own scoring (bonuses,
  fumbles, kickers and DEF tiers all changed; see `rules()`). Asset valuation: a player counts
  for whoever received him even if they flipped or cut him, so a flip is judged in its own
  trade. Rentals (reversed player-for-player within 21 days, 13 of them in 2015-16) count only
  until the return, and the return is excluded from every ranking.
- **Checked** against Yahoo's own weekly points on team pages: mean miss 0.11 per player-game.
- Team names are mapped to managers through `data/ledger.json`. "Unknown" (two 2011 teams)
  and "Greg (unmatched)" (both 2013 Greg teams) are left out of career tables, as in the Trophy Room.
- Trade ids (`2016-089`) are the chronological index over all seasons. Adding an earlier trade
  would renumber them and orphan the notes in `trade_notes.py`, so append only.

## The season opener

`opener.js` owns `index.html` from the end of the draft until the first real score lands.
Three data dependencies: `data/projections.json` (the model), `data/schedule.json` (this
week's pairings) and `data/season.json` (all the writing and the poll definitions). Editing
copy means editing `season.json` — do not put prose in the JS.

Win probability is `phi(diff / (WEEK_SD * √2))` with `WEEK_SD = 26`. That is per team, so
the margin's SD is 26√2 ≈ 37, which is why a five-point projected edge is only ~55%. That
flatness is correct and the page says so; do not "fix" it by shrinking the SD. The filled
part of a matchup bar is always the **favourite's** share and grows from the favourite's
side, so red never sits next to the underdog. When both sides round to the same number the
card goes neutral grey rather than crowning one of them.

Playoff odds are 8,000 Monte Carlo seasons over a random balanced schedule, because Yahoo
will not give a logged-out visitor weeks 2 to 14.

## Testing

There is no test suite. Before pushing a JS change, serve the folder and click it:

```
python3 -m http.server 8000     # then open http://localhost:8000/roast.html
```

Check the console is clean, and check it at 390px wide as well as desktop — most of the
league reads this on a phone.
