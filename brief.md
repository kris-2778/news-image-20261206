# Brief — news-image-20261206 (Sunday 6 December 2026)

Entry for make.fun's "Sum up 6 December's world news in one image".
Bounty page: https://make.fun/bounty/news-image-20261206
Repo: https://github.com/kris-2778/news-image-20261206

## Changelog

- **v3 (2026-12-06, Lazy's feedback on v2)** — layout, typography,
  colours, map, briefs 14–37 and footer unchanged; four small
  refinements only:
  1. Card 12 badge "26 DEAD" → **"3 INJURED"**, and the scene redrawn
     as a calm tunnel inspection / medical recovery scene (lamplight in
     the mouth, helmeted inspectors, stretcher with a medical cross,
     medical sign) instead of active flames. Why: the Dec 6 story is
     the three badly hurt survivors stabilising + the probe ordered;
     the 26 deaths were the Dec 5 toll (the fire was first reported
     5 Dec), so the badge must not repeat them.
  2. Card 7 badge "22, KILLED" → **"22 KILLED"** (stray comma removed;
     the headline keeps its commas — "surfer, 22," is correct there).
  3. Card 6 phone scene: the tiny blurry "UNDER 16" text inside the
     phone screen is gone, replaced by a crisp geometric no-entry
     mark (circle + slash) under the lock; no small lettering left in
     the scene.
  4. Numbers strip: the six figures are now justified with equal gaps
     between them (was a fixed 152 px grid, which left a visibly tight
     gap after the wide "1,536,000"); separators sit at the gap
     midpoints. The span is shortened just enough that the last
     column's description ("Channel arrivals, Sat record") still fits
     inside the right edge instead of being clipped.

## Deadlines and prizes

- Entries close: **2026-12-08T00:00:00Z** (Dec 8, 08:00 Beijing).
- Results due: 2026-12-22.
- Prize: **$100 USDC, 50 places** — 1st $20 / 2nd $12 / 3rd $6 /
  4–10th $2 / 11–50th $1.20.
- Repo must be created after the edition opened (00:00 UTC, Dec 6).
- Build: `python3 render.py` → `entry.png` (1024×1024, < 1 MiB,
  deterministic — two runs produce identical bytes).
  `python3 main.py` copies `entry.png` to `/output/entry.png`.

## Rules the image follows

- 37 stories, all happened or first reported on Sun 6 Dec 2026:
  3 heroes + 10 secondary cards + 24 ALSO briefs.
- Every card carries its source(s) and a status badge:
  CONFIRMED = 2+ outlets · REPORTED = one outlet or a local count ·
  CLAIM = one side, unverified · OFFICIAL = the body's own statement.
- Scenes are drawn illustrations, never photographs.
- Card summaries and ALSO rests were shortened by the builder to fit the
  fixed two-line / one-line layout; every number, name and place on the
  image is kept. Full wording for each story is recorded below.
- Nothing in the image is invented. Anything not fully verified at build
  time is listed under "Honest notes" below.

## Heroes

1. **Israel kills Hamas military chief in Gaza strike** — CONFIRMED
   (REUTERS · XINHUA). Overnight strike on a Gaza City apartment killed
   Nafez Sbeih, head of Hamas' armed wing, and five others, incl. two
   children. Netanyahu ordered the strike with his defence minister; Hamas
   has not confirmed it. Gaza's toll is 74,000+.
2. **Schumer to retire in 2028: 'pass the torch'** — CONFIRMED
   (NYT · REUTERS · AP). Sen. Chuck Schumer, 76, told the New York Times
   he will not seek re-election in 2028, ending a career begun in 1974.
   He leaves as Democrats retake a 56–44 Senate majority; his seat and
   the leadership race now open up.
3. **Barrick halts Reko Diq mine after hostage massacre** — CONFIRMED
   (AP · CNN · REUTERS). Barrick suspended all work after militants
   killed 9 — 1 Australian, 2 South Africans, 6 Pakistanis — and seized
   23 hostages; 19 freed. 1,693 people were rescued; all 7 attackers
   killed. The BLF claimed the attack.

## Secondary cards

4. **Barrow leads the count, no winner yet** — REPORTED
   (ALKAMBA TIMES · REUTERS). With 72.53% reported, Barrow leads on
   242,217 votes (39.84%) ahead of Darboe's 208,438; only the IEC can
   declare.
5. **127 drones overnight, 24 hurt in Zaporizhzhia** — CONFIRMED
   (UKRAINE AIR FORCE · UNITED24). Russia launched 127 drones overnight;
   117 were shot down. At least 24 hurt in Zaporizhzhia, incl. four
   children.
6. **Meta bars 1.5m under-16 accounts** — OFFICIAL (REUTERS · META).
   Meta has barred 1,536,000 Australian under-16 accounts since the
   world-first ban began — 1m+ on Instagram, 477,000 on Facebook.
7. **Shark kills surfer, 22, on NSW south coast** — CONFIRMED
   (NSW POLICE · REUTERS). Phillip Davies, 22, died in a suspected great
   white attack at Handkerchief Beach; beaches closed from Dalmeny to
   Bermagui.
8. **Eisenkot has until midnight to form a government** — CONFIRMED
   (AP · REUTERS · CNN). Opposition leader Gadi Eisenkot must tell the
   president by midnight he has a government — or seek a 14-day extension.
   He is short of 61 seats.
9. **Wall Street goes 23/5 from tonight** — OFFICIAL (NPR · BARRON'S).
   Five US exchanges will trade stocks 23 hours a day, five days a week;
   Nasdaq's weekly hours rise from 80 to 115.
10. **Norris seals first F1 title in Abu Dhabi finale** — CONFIRMED
    (SKY SPORTS · AP · PITPASS). **Verified final result:** Verstappen
    won the race, Piastri was 2nd, but Norris's 3rd place clinched the
    drivers' title by two points, 423–421. Do not use any interim
    lap-40 state.
11. **Tanker 'hits mine' east of Hormuz, IRGC says** — CLAIM
    (IRNA · CENTCOM). Iran's IRGC Navy said a tanker that had switched
    off tracking struck a naval mine and caught fire; no name, flag or
    casualties given.
12. **Tunnel-fire injured stabilising; probe ordered** — CONFIRMED
    (XINHUA). Three seriously hurt survivors are stabilising; the State
    Council will oversee the probe into the fire that killed 26 in the
    Jikeng Tunnel, Fujian.
13. **Bitcoin steadies near $45,000 after crash** — CONFIRMED
    (MOTLEY FOOL · COINGLASS). Bitcoin traded near $45,154 on Sunday
    (+4.88%), recovering from Friday's plunge below $42,000 that
    liquidated $2bn+ of longs.

## ALSO briefs (14–37)

14. Channel crossings hit record day — 823 arrivals Sat, most since
    Oct 2025 (Home Office)
15. Gaza winter aid — 114,000 tents, 9,700 trucks in; flu jabs begin
    (COGAT)
16. Houthi drone(s) over Riyadh — intercepted Sun morning; count
    disputed (SPA)
17. Beirut protests, day 6 — against Hezbollah smugglers' referral
    (The Times)
18. ICC to resume Duterte trial — on Monday, witness 'P-1400'
    (Philstar)
19. Congress wins big in Ladakh — 5 of 8 councils, 50 of 97 seats
    (Hindustan Times)
20. Modi posts '2026 Wrapped' — 7.9% growth, India–EU pact, 300 GW
    clean power (PMO)
21. KL Rahul named ODI vice-captain — for Sri Lanka series, Gill
    captains (CareerIndia)
22. Storm warning for Ubatuba — orange alert on São Paulo coast
    (INMET)
23. Texas plant 'spewing carcinogens' — tests at exempted Port Neches
    plant (NYT)
24. El Niño weakens warming defence — drought and fires hit a key
    buffer (NYT)
25. Stockholm's over-55s bar — lines out the door for age-restricted
    nights (NYT)
26. US–China AI race — 'a world of nervous spectators' (NYT)
27. Sympathy in China for Huang — after Nvidia chief's Congress
    grilling (NYT)
28. Greens rethink after defeat — 'a stinging defeat' forces a new
    playbook (NYT)
29. NY rape-law reform blocked — how Democrats stalled the change
    (NYT)
30. Gambia's marble vote at risk — drums-and-marbles system may be
    replaced (NYT)
31. US funding runs out Fri 11 Dec — no deal yet; shutdown from 12 Dec
    (Shutdown tracker)
32. Abu Dhabi Ukraine talks stall — Moscow firm on territory as strikes
    hit grids (Nexus Europa)
33. Russia claims 1,336 drones downed — [CLAIM] incl. ~600 aimed at
    Moscow (Def. Ministry)
34. Kerch bridge hit again — road span down, traffic halted (Aksyonov)
35. Trump Media margin call — on $200m Blockchain.com loan in crash
    (Reuters)
36. Premier League Sunday under way — Everton–Fulham 1–1,
    N'castle–S'land 0–0; derby 16:00 GMT
37. IDF: two Hamas commanders killed — in Tuesday strikes; 3 Israelis'
    remains found (IDF)

## Numbers strip

- 1,536,000 — under-16 accounts barred, Meta
- 72.53% — of Gambia results reported
- 1,693 — rescued at Reko Diq mine
- 127 — Russian drones at Ukraine
- $45,154 — bitcoin, up 4.88% Sunday
- 823 — Channel arrivals, Sat record

## Timeline (UTC)

- ~03:00 Gaza strike kills Hamas chief
- 06:08 Meta teen-account report
- 08:32 Reuters: Hamas chief killed
- 10:09 Schumer retirement reported
- 13:00 Abu Dhabi GP lights out

## LEFT OUT (first reported 5 Dec or earlier)

On the image, one line fits five items: Hasan executed by firing squad
5 Dec · F-16 downed 4 Dec, first reported 5 Dec · Bitcoin below $42,000,
4–5 Dec · Fujian tunnel fire first reported 5 Dec · Hadjar's maiden F1
pole, 5 Dec. The remaining three excluded items are recorded here:
IRGC tanker claim, 5 Dec · Papua toll 62, 4 Dec · Chelsea 3–0 Liverpool,
5 Dec.

## Honest notes — what is NOT fully verified

- **Gambia winner NOT declared.** Barrow leads the count (39.84% on
  72.53% reported); the card says "no winner yet" and only the IEC can
  declare. Do not present Barrow as the winner.
- **Eisenkot outcome pending at build time.** The midnight deadline had
  not passed when the image was built; the card states the deadline and
  the 14-day extension option, not an outcome.
- **Kerch bridge (34) is a single-outlet claim** (Aksyonov). It is in
  ALSO as a brief, not a card, and the source is named.
- **Houthi drone count over Riyadh (16) is disputed** — the brief says
  so; the number of drones is not stated.
- **Tanker mine strike (11) is a CLAIM** — IRGC Navy's word only; no
  tanker name, flag or casualties were given. Badged CLAIM, never
  upgraded.
- **Russia's 1,336 drones downed (33) is a CLAIM** from its Defence
  Ministry, marked [CLAIM] in the brief.
- **Gaza toll "74,000+"** is the figure reported at the time of the
  strike coverage; it moves with each update.
- **F1 result (10) is the verified final result** (Verstappen won,
  Piastri 2nd, Norris 3rd, title 423–421). Multiple outlets agree.

## Submission steps (for the parent session)

1. Show Lazy the image; revise on his feedback (aim before 00:00, but
   the hard deadline is Dec 8, 08:00 Beijing — do not rush or cut
   corners if revisions run late).
2. Create public repo `github.com/kris-2778/news-image-20261206` (verify
   login is kris-2778 / kris2778@163.com — never bingbingli, suspended).
3. Upload main.py, render.py, entry.png, brief.md, README.md, LICENSE;
   set About website to the bounty page; add topic `makefun`;
   upload `.makefun/owner.json` with wallet
   `4Sa8BkVHSGxorCGD7giXvsPFcqDMhQMjaQFbDcmhwufQ`.
4. Bundle the build sessions with the kit CLI
   (`--provider ipnext --effort default --mcp none`), redacting the
   phone +86 17880653746 and the name 李争一; attach token-usage records
   (standing consent, 2026-12-06). Run the kit check.
5. Submit on make.fun only after Lazy approves the image; the entry
   signature is his Phantom signature — never ask for a seed phrase or
   private key, never pay anything, never submit a mock-up.
