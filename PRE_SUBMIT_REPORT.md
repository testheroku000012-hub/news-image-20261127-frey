# PRE-SUBMIT REPORT — news-image-20261127 (Frey, @il1-bam)

**Edition:** "THE WORLD TODAY" — Friday 27 November 2026
**Repo:** https://github.com/testheroku000012-hub/news-image-20261127-frey
**Entry:** entry.png 1024x1024 RGB, 403,395 bytes (<= 1 MiB), sha256
`dc09b6c63e40cb135503220e8aec3b30c6d01eb6c736dbeb9c9bbea2cc79fcdb`
**Status: BUILT FROM SCRATCH + LOCALLY VERIFIED. Kit check + bundle in
progress (parent re-bundles + submits). Entries close 29 Nov 07:00 WIB.**

## Entry

- Hero is the NUMBER: Brent **$96.57** as a giant figure with a tanker +
  flame scene (Strait of Hormuz), "BRENT CRUDE — HIGHEST CLOSE SINCE
  6 NOV / +$1.96 (+2.07%) ON THURSDAY", body: Iran says mines hit 2
  tankers in Hormuz; Jazan refinery struck — 1 killed, ops halted;
  Houthis claim Ras Tanura hit, drones downed.
- Markets band (WED 25 NOV): Dow 50,182.95 +0.33%, S&P 500 7,182.78
  −0.25%, Nasdaq 23,585.80 −0.62%; "US CLOSED THU — THANKSGIVING".
- Leads as layered scenes, each in its own palette: DOW ERASES
  1,100-POINT PLUNGE (navy, V-chart LOW 48,914 / CLOSE 50,183) and UK
  NET MIGRATION FALLS TO 77,000 (pine, bars 204,000 vs 77,000).
- Six briefs with mini-icons + dates: NZ one seat short (65 of 130),
  9 killed in Gaza, 31 killed in Cairo, Bangkok refinery blast,
  Kim: bigger arsenal, Bank of Korea 3.25%.
- Trust layer: DATE CHECK (every story's date) + SOURCES footer.
  Dateline Fri 27 Nov 2026. Map and ALSO ON dropped (weakest elements;
  breadth is carried by leads + briefs).

## Research (verified 27 Nov 2026, primary/wire sources)

- Brent $96.57 settle Thu 26 Nov, +$1.96 (+2.07%), highest close since
  Fri 6 Nov (Morningstar/Dow Jones Data Talk 26 Nov 15:10 ET;
  corroborated by Reuters 27 Nov). WTI had NO settlement Thu 26 Nov
  (Thanksgiving) — no WTI close printed. The "1.2%" figure in one
  Reuters text is wrong arithmetic (1.96/94.61 = 2.07%); 2.07% used.
- Dow Wed 25 Nov: closed 50,182.95, +164.25 (+0.33%), after falling
  1,100+ points intraday to a low of 48,913.74; S&P 7,182.78 −0.25%
  (−18.31); Nasdaq 23,585.80 −0.62% (−147.73); intraday S&P −3.2%,
  Nasdaq −4.6% (AP final figures via Barchart/CNBC; TradingView,
  FinanceFeeds). Nvidia −3.91% to $149.30; core PCE 3.3% vs 3.2%
  expected. Zacks/State Farm "Wed closes" (S&P 7,201.09 etc.) are
  Tuesday's closes mislabelled — rejected.
- UK net migration 77,000, year to June 2026, lowest since 1997
  excluding the pandemic, down 62% from 204,000; 738,000 arrived,
  661,000 left (ONS release 26 Nov 2026; Reuters).
- Jazan refinery: projectile struck Thu 26 Nov, Nepalese worker killed,
  several wounded, some operations halted, fire controlled (Saudi
  Energy Ministry via Reuters/CNN, 26 Nov). Ras Tanura hit is a Houthi
  CLAIM the coalition disputes (4 drones intercepted); Hormuz mine
  strikes are IRAN'S CLAIM (IRGC via Tasnim), UKMTO confirms one tanker
  struck by an unknown projectile 25 Nov. All three are attributed on
  the page, never merged into one "confirmed" attack.
- NZ final count published Fri 27 Nov: coalition (National 40, ACT 13,
  NZ First 12) 65 of 130 seats, one short of a majority; Opportunity
  7 seats holds the balance (Reuters/Electoral Commission).
- Briefs: Gaza 9 killed overnight 26 Nov (Reuters); Cairo tanker fire
  31 killed, 21 hurt, 25 Nov (Reuters/CNN); Bangkok refinery blast 9
  hurt, 3 critical, 26 Nov (CNN/AP); Kim orders nuclear expansion,
  25 Nov (KCNA via Reuters); Bank of Korea +0.25 to 3.25%, growth
  3.9% for 2026 (WSJ, 26 Nov).
- Rejected: Hong Kong Tai Po fire "168 dead" (26 Nov 2025 — the 2026
  coverage is the anniversary); $621.9m Ukraine aid (unverifiable
  aggregator line); DR Congo Ebola "12,000 cases" (unverifiable);
  FTSE/DAX Thu closes (secondary sources disagree); precise gold close
  (sources differ by timing).

## Verification (local, PASS)

- Two-run determinism (PYTHONHASHSEED=0): draw27.py twice ->
  byte-identical sha256 `dc09b6c6…`; main.py twice (normal +
  `python3 -S`) -> identical sha256, matching entry.png.
- main.py stdlib only (os, shutil, struct); validates PNG signature +
  IHDR 1024x1024 + <= 1 MiB before copying.
- IHDR: 1024x1024, 403,395 bytes <= 1 MiB.
- Visual QA at 1024px: markets-band overlap FIXED (restructured to two
  lines), LOW label moved clear of the V-chart leg, V-chart close dot
  sits above the open dot (close 50,183 > open ~50,019). Garbled scan:
  all names/numbers consistent (Hormuz, Jazan, Ras Tanura, Luxon,
  Opportunity, 96.57, 2.07%, 1,100, 48,914, 50,183, 77,000, 204,000,
  738,000, 661,000, 65/130, 9, 31, 21, 3.25%, 3.9%); no garbled line,
  no overlap.
- 300px thumbnail checked — masthead, giant $96.57, OIL UNDER FIRE,
  both lead headlines + giant numbers (1,100 / 77,000) and all six
  brief TITLES are legible; brief body text is small (secondary).
- Fit checks: every text block asserted inside its panel at build time
  (fit() shrinks fonts to fit; wrap() bounds brief bodies).

## 10 Prompt Nemesis — applied (self-score, prompt 4)

1. Autonomous: built, verified and iterated SOLO (no Hub — office
   disbanded 27 Nov), without per-step waiting, per the 13:07
   auto-run order ("gk usah nunggu chat gw ... buat entry aja
   auto submit").
2. Anti-hallucination: every number/name checked against primary
   sources; WTI close NOT printed; Zacks mislabelled closes rejected;
   claims attributed (Iran says / Houthi claim / confirmed Jazan).
3. Impartial critique (3 counter-opinions, all addressed):
   (a) hero is oil/market-heavy vs the NZ deadlock (a Fri 27 Nov
   event) — the oil attacks are the freshest global story with a hard
   number; NZ is brief 1 (top brief);
   (b) the Dow lead reuses a Wed story under a Fri dateline — labelled
   WED 25 NOV explicitly, markets closed Thu (Thanksgiving); a Friday
   paper reporting Wednesday's close is standard;
   (c) dropping the map loses geographic breadth — breadth is carried
   by leads + briefs across 8 regions; the map was the weakest visual.
4. Maximum Polish self-score /100: accuracy 97, practicality 95,
   uniqueness 90, ease of understanding 94 -> **94/100**.
   Fixes made in polish: markets-band overlap, LOW label position,
   V-chart close-dot height. Now at diminishing returns (mentok).
5. Deep research: primary sources with timestamps (Morningstar/Dow
   Jones, ONS, Reuters, AP, WSJ); dissenting figure (Brent "1.2%")
   resolved to 2.07%; rejected stories listed above with reasons.
6. Sellable idea mining: differentiators are the giant-number hero,
   layered per-lead scenes, per-lead palette, trust layer,
   supersampled craft — vs flat newspaper entries.
7. Cut wasted work: map + ALSO ON dropped; FTSE/DAX + gold close
   dropped (unverifiable/disputed); only verified stories kept.
8. Backward calculation: goal top-50 (news-24 R3 bar 81.77%) ->
   hero rebuild -> layered leads -> trust layer -> verify -> kit
   check -> parent submits before 29 Nov 07:00 WIB.
9. Anticipate failure (top risks): judge prefers another style
   (mitigated: R1 winner patterns); a rounding nitpick on 48,914 /
   50,183 (rounded from 48,913.74 / 50,182.95 — labelled LOW/CLOSE,
   rounding transparent); kit authorship fail (mitigated: fresh code
   written in this session, no v2 files read); quota/timing (submit
   early, deadline 29 Nov 07:00 WIB).
10. AI expert team: researcher verified facts; planner set hierarchy +
    patterns; executor wrote the code; quality supervisor ran visual
    QA + fit checks + determinism.

## Kit check

- (to fill after bundle + check; parent re-bundles with --muse-usage
  for thinking_priced, as in news-24 v2.)

## Files

- Work dir: ~/workspace/goals/make-fun-bounty-competition/work/news-image-20261127/
  (draw27.py, main.py, entry.png, README.md, PRE_SUBMIT_REPORT.md)
- Kit dir: ~/workspace/goals/make-fun-bounty-competition/work/news-image-20261127-kitdir/
- Prompt file: ~/workspace/goals/make-fun-bounty-competition/work/news-image-20261127-prompt.txt
  (Nemesis's verbatim standing orders, 22:24 + 13:07)
- Repo: testheroku000012-hub/news-image-20261127-frey (to push via push-snapshot)
- Kit init anchor: makefun anchor a16531d34797f2951bd42fc4949736008d8f1791
  round 34318887 (drand quicknet)
