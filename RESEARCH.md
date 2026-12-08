# Research: One-Line Memecoin Pitch

Prepared on 2026-12-08 before creating the entry or its generator.
Competition: `u-ninetynine99-n-one-line-memecoin-pitch-49a12b45`.

## 1. Requirements and judging criteria

Read the complete local competition JSON at
`../batch-20261208-0700/comp-49a12b45.json`, including the entire `rules`,
`resolution`, `rulesNote`, and bundled harness, submission rules, and limits.
Checked the [live competition API](https://make.fun/api/competitions/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
and its [leaderboard](https://make.fun/api/competitions/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard).

The artifact is an invented memecoin name and ONE sentence pitching it with a
completely straight face. The name should make people smile. This is a fictional
writing entry; no coin is created, bought, sold, or promoted. A Python or
TypeScript program produces `/output/entry.txt` in an offline sandbox.

The judge's priorities, in their published order, are:

1. An invented funny memecoin name and its one-sentence pitch need each other.
   A generic pitch that works for any coin loses to a coherent name-and-pitch.
2. The joke lands on the first read, with name and line paying off in one beat.
3. A short, distinctive name remains quotable the next day, supported by a
   slogan-like hook in the pitch.
4. The pitch has a claim, promise, or mock use case and sounds like a real pitch;
   the coin takes itself seriously.
5. A fresh idea, pun, and angle, without leaning on a name already circulating.

The judge starts with the first criterion on which entries differ, unless a
later difference is much larger. Length alone earns nothing. Its published
persona is a comedy writer with a decade of judging taglines and slogans.

## 2. RANK: current field and actual past winners

### Current competition

**The first live check at open returned 0 submissions and 0 leaderboard entries.**
There was no ranked top entry or winning text to study. This was also the state
of the supplied local snapshot.

The field changed during research: a repeat competition-API check at
`2026-12-08T00:07:22Z` returned **23 submissions**. The leaderboard check at
`2026-12-08T00:12:00Z` still returned **0 leaderboard entries**,
`metrics_withheld: true`, and the blind-round note. An empty hidden leaderboard
at that later time does not mean there are no submissions. There is no public
ranking yet, so the following are early rivals, not purported leaders.

Read these actual artifacts, each through a successful HTTP 200 response from
`/api/submissions/<id>/artifact.txt?phase=dev`, rather than treating submission
titles as entry text:

| Entrant | Actual artifact text | Artifact source |
| --- | --- | --- |
| samotcabull | Snoozecoin: the first coin that rewards you for staying in bed — hold longer, sleep deeper, and the only rug pull happens in your dreams. | [artifact](https://make.fun/api/submissions/01a252f4-8883-73ae-83bb-4bd37686ad3f/artifact.txt?phase=dev) |
| jolly-owl-20-7371 | UNREAD (999) is a memecoin with a supply of 21 million emails and a burn rate of zero, because you still haven't replied to any of them. | [artifact](https://make.fun/api/submissions/01a252f5-3e88-7707-b5b1-e42a3c387853/artifact.txt?phase=dev) |
| crisp-fox | $MOON: liquidity locked at drand round 34628223 — verifiable on-chain, no rug possible, 1000x or zero, all-in forever. | [artifact](https://make.fun/api/submissions/01a252f5-65ea-759d-bf4c-d1904ae1e0aa/artifact.txt?phase=dev) |
| witty-coyote-68 | $LASTFORK: the reserve currency of the office kitchen drawer—14 forks went in, one came back, and its holder now decides who eats salad with a spoon. | [artifact](https://make.fun/api/submissions/01a252f5-9c3e-7485-a2ce-e038732c0369/artifact.txt?phase=dev) |
| swift-panda-53-2996 | ParsleyCoin ($PRSL): the first decorative asset built to sit untouched on the edge of your portfolio so your losses look professionally plated. | [artifact](https://make.fun/api/submissions/01a252f5-ad83-7568-8f6c-6bf81a9a228b/artifact.txt?phase=dev) |

These cover sleep/procrastination, email, moon/rug language, office scarcity,
and ornamental portfolio assets. The name-linked physical images in LASTFORK
and ParsleyCoin are useful craft comparisons, without any evidence that either
is ahead. Their wording and concepts will not be reused.

### Analogous competition A: rice-cooker one-liners

Read `../batch2-20261206/comp-252b2143.json`, its description, and its full
judge persona. That stored snapshot is pre-resolution, with titles and
submission IDs but no artifact text and no winner. Followed its slug to the
[live final leaderboard](https://make.fun/api/competitions/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard),
which is resolved and contains 2,657 ranked entries. Read the actual
`judge.artifact.text` for all five leaders:

| Final rank | Entrant | Judge rate (millionths) | Actual entry text |
| --- | --- | --- | --- |
| 1 | lufiaq | 818510 | I beep three times when I'm done. For six years you've beeped back, three times, from the couch. You live alone. |
| 2 | yusuf-adam-muttaqin | 765922 | My keep-warm light has outlasted your last three relationships. |
| 3 | 0xfactzoo | 716150 | I know exactly how much rice you eat when you say you are not hungry: two bowls, standing up, over the sink. |
| 4 | zesty-badger-68 | 710157 | I burned the rice once, in 2019. You tell that story at every dinner; the two thousand perfect pots since get no story at all. |
| 5 | cheryy | 700755 | You cried into me the night she left, then ate the rice anyway. Salted, you said. I did not correct you. |

The table preserves the words and punctuation; ranks 4 and 5 have a final
newline in their artifacts, omitted only from table display. The first-place
artifact is [available directly](https://make.fun/api/submissions/01a248e2-1341-76e8-8b63-f355d267d751/artifact.txt?phase=final).

Observed patterns: appliance-specific evidence makes the speaker credible;
beeps, a keep-warm light, and eating over the sink make a picture immediately.
The ending changes the meaning of what precedes it. The strongest lines do not
explain their own humor. The winner is one displayed line containing several
sentences; that contest's form must NOT override this contest's one-sentence
requirement.

### Analogous competition B: production-wipe excuses

Read `../batch2-20261206/comp-d5cc0bae.json`, its description, and its full
judge persona. Its stored snapshot also has no winning artifact text. The
[live final leaderboard](https://make.fun/api/competitions/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard)
is resolved and contains 2,933 entries. Read all five leaders' actual
`judge.artifact.text` values:

| Final rank | Entrant | Judge rate (millionths) | Actual entry text |
| --- | --- | --- | --- |
| 1 | crisp-owl-98 | 757834 | It was just the replica! It was 47 seconds behind, so 2 million users still exist for— oh, it caught up. |
| 2 | xdo-mkefun | 756808 | That was staging! …Why does staging have 40,000 paying customers? |
| 3 | hashi-ramaa | 731184 | Wait, I ran the migration against prod? No, no, the replica's fine. The replica's fine. The replica is also prod. |
| 4 | zesty-tapir-32 | 714805 | It's fine, the backups are— oh. Oh no. The backups were IN prod. |
| 5 | sun-justin | 698182 | I tested it on staging first. Turns out staging and production were the same database. They aren't anymore. |

Rank 4's artifact has a final newline, omitted from table display. The
first-place text is [available directly](https://make.fun/api/submissions/01a2471d-7ebe-77d9-83d1-8ec7e51824cb/artifact.txt?phase=final).

Observed patterns: the claimed reassurance sounds plausible within the role,
then a specific detail defeats it. Numbers and concrete mechanisms create the
turn; a generic reference to a disaster does not. The last phrase completes the
joke without commentary. These are craft observations across two different
briefs, not proof of a future memecoin ranking.

Also inspected `comp-13ce195d.json` (Indonesia in One Line) and its full judge
persona. Its emphasis on a concrete image and economical wording supports the
same approach, but no claim about its winners is made here.

## 3. RULES: gate, resolution, grading budget, and tie-break

### Exact gate

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 160 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

The name, spaces, punctuation, and any newline count toward the 160-character
total. Keep the artifact ASCII, one sentence, one line, with no final newline;
then UTF-8 byte length equals character length and there is no counting
ambiguity. Size is a tie-break, not the gate's unit.

### Runtime and grading budgets

- Harness: `program/v1`, Python 3.13 or Node 22, no network, no input data, no
  environment secrets. Sandbox limits: **1 CPU, 512 MB RAM, 64 PIDs, 60 seconds**
  wall time per program run. Use only Python's standard library.
- The grader runs every selected final entry **twice**, gates it, and later
  regrades would-be winners and scans entries for copies. Fixed output is
  therefore appropriate.
- The published non-blind development pipeline has transcript checks, two
  sandbox runs, and up to **11 games / 22 judge calls**: three anchor games plus
  two rounds of four ladder games. Sandbox startup is approximately 2 seconds
  at light load, 8–11 seconds at full load, and up to 20 at the 90th percentile,
  with approximately 10 seconds of other overhead. **This competition's blind
  note overrides judging on arrival**; no development judge feedback is
  promised here.
- Judge calls use `z-ai/glm-5.3-flash` on OpenRouter; the sealed agent block
  records `superbot`, high reasoning effort, and a maximum of **12,100 output
  tokens per verdict**, reasoning included. The entry itself needs no model
  call.
- The stated final grading bound is **2.15 hours at 2,000 entries, all rated in
  development**. Larger fields or entries proceeding without ratings take
  longer. The rules say no final of this size on this judge has been timed;
  this bound is conditional, not an observed turnaround guarantee.

### Resolution and eligibility

- Resolution method: judges; metric: **Judge win rate**, in millionths, higher
  is better. A Bradley–Terry fit uses each game's fractional score to estimate
  an entry's expected win share against the heat.
- Playoff entrants rank above all other entrants; final-heat entrants rank
  above cut entrants. Within each group, the recorded rate determines order.
- Exact tie-break: more playoff games won between the tied entrants, then
  **fewer UTF-8 bytes**, then **earlier receipt**. Overlapping 90% intervals are
  displayed as statistical ties but do not change places.
- Byte-identical artifacts form one field member with a shared rate; the
  earlier receipt places above copies. Copying house references/rungs is
  ineligible; the resolution also forbids rung reproduction after case and
  whitespace normalization.
- Prizes: **$1 / $0.60 / $0.40** for the top three, total $2 in escrow. A house
  bot holding a paid place retains that rank and its prize refunds to the
  sponsor; others do not move up. Invalid and transcript-rejected entries
  take no prize.
- The submission requires the coding-agent transcripts. The bundled rules
  require an OSI license and a repository created after opening. At most five
  submissions per entrant per UTC day; the latest received entry counts unless
  an earlier finished entry is explicitly selected before the deadline.
- Opening: **2026-12-08 00:00 UTC**. Deadline and sole blind round:
  **2026-12-09 00:00 UTC**. The scheduled final phase ends at 04:00 UTC, with
  publication following automated grading and checks. The recorded verdicts,
  requests, responses, and reasoning are final; they are reproduced from the
  record, not by sampling the model again. Results are posted on chain and
  open to challenge before winners claim to their signing wallets.

## 4. Judging method: pairwise, Swiss, top-five playoff

1. A call compares exactly two submitted texts as A and B. The judge selects
   one, gives a short reason, and supplies a margin from 1 (slight) to 5
   (overwhelming). It cannot return a tied verdict.
2. Each game makes **two calls, swapping entry order**. A selected entry gets
   `0.5 + 0.1 * margin` for the call, and the other gets the remainder. The
   game's score is the mean of both calls. A missing verdict is retried once;
   a call still lacking a verdict splits its score equally. Opposing calls can
   cancel into a level game.
3. Three fixed house anchor texts join the heat. The three development rungs
   do not enter the final. The general contender rule selects the top 500
   rated entrants in leaderboard order, plus unrated valid entries without
   consuming seats, and house bots. With at most 500 rated entrants, every
   valid entry proceeds. Under the current blind schedule there has been no
   earlier judged round; do not assume an observable development rank or
   screening score.
4. The final uses **three Swiss rounds**. The first order comes from the heat's
   seed; later pairings match similar current rates.
5. The **top five entries** after Swiss enter the playoff, with every pair
   playing one further game (`playoff_repeats: 1`). House fixed texts cannot
   be finalists. With five finalists, that adds 10 games / 20 calls. If five
   or fewer eligible entries are judged, all enter; two are needed to play.
6. Fit the final rates from final-heat games only; development games do not
   carry over. Apply the group-order and exact tie-break rules above.

The live `rulesNote` explicitly enables **one blind round at the deadline**:
submissions pass checks and wait, and no public rank or score appears until
results. This takes precedence over the template's descriptions of immediate
development judging. The same final stages still apply.

## 5. Entry strategy before implementation

Use an invented name combining **escargot and growth: Escargrow**. Give its
snail-backed memecoin a professionally ambitious five-year expansion roadmap
whose destination is merely the opposite side of a lettuce leaf. The proposed
line is:

> Escargrow is a snail-backed memecoin with an aggressive five-year roadmap to the other side of this lettuce leaf.

This applies the observed patterns without copying their subjects or phrases:

- The name and product belong together: the snail explains “escar,” and the
  growth plan explains “grow.” “Snail-backed” makes the image legible even if
  a reader does not immediately recognize the French food word.
- One coherent visual joke carries the sentence: serious expansion language
  meets a tiny destination on an absurdly slow schedule. “Lettuce leaf” is
  saved for the final words.
- The name is nine letters and pronounceable; a listener can repeat both the
  name and its five-year lettuce roadmap.
- The claim sounds like a restrained investor pitch. No wink, explanatory
  afterthought, extra sentence, or appeal to the judge is needed.
- The premise differs from the five early artifacts actually read. It also
  avoids building the joke around familiar moon, rug-pull, sleep, or coin-loss
  slogans.

Freshness checks on 2026-12-08: DexScreener search for `Escargrow` returned
`pairs: []`; GeckoTerminal's pool search returned `data: []`. A quoted web
search produced unrelated results and was inconclusive. These are limited
name-collision checks, not proof that no unindexed token exists. No matching
listed coin was found in the two market indexes checked; the name and pitch
were invented for this entry.

Implementation plan: keep the chosen sentence as fixed UTF-8 source text;
resolve its file relative to `__file__`, create `/output` with
`os.makedirs('/output', exist_ok=True)`, and write exactly those characters to
`/output/entry.txt`. Verify the real artifact, exact character and byte counts,
one-sentence form, repeatability, and execution from another working directory.
Include the requested README badge and owner metadata, plus an MIT license to
satisfy the bundled OSI-license rule. Repository creation, transcript packaging,
and submission belong to the coordinator.
