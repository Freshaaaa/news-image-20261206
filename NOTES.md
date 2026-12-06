# News-image 6 December 2026 — build notes

Competition: news-image-20261206, "Sum up 6 December's world news in
one image". $100, top 50 paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2,
11th–50th $1.20). Opens 2026-12-06T00:00:00Z (6 Des 07:00 WIB);
deadline 2026-12-08T00:00:00Z (8 Des 07:00 WIB). Force_Last: last
submission before deadline is final. Max 10/day, 20 total.

Judge: z-ai/glm-5.3-flash, pairwise. Criteria in order: (1) one day's
news + names the day; (2) selection + breadth; (3) reads (viewer can
tell what happened from image alone); (4) faithful (as reported, no
hype/speculation as fact); (5) craft (one clear composition, legible
at ~300px, no smears/garbled text).

Entry: program (main.py) writes /output/entry.png, PNG/JPEG <=1 MiB,
<=1024x1024, no network, two runs byte-identical.

## Repo

GitHub Freshaaaa/news-image-20261206, created 2026-12-06T05:28:25Z
(after opening). Anchor 1e860ab08aa519f8a221a4275002f2d670a34c4d,
drand round 34577186. Wallet xkwd4NjiHcKhEFiMR3fYvy5ay6AuGYkVciY5WSaYWRA.

## Design (from news-5 v3, which reached 82.7% reproduces)

Rank-2-style FRONT PAGE (cream bg, navy dateline, red datecheck):
kicker + big serif dateline + red ticker, 6-stat black bar, coverage
line, hero with drawn scene + simplified world map with pins, story
cards each with drawn scene-thumb + number + region + CONFIRMED /
REPORTED badge + headline + 2-line body + source. No micro-text
briefs (v2's 10.5px text was unreadable at the judge's ~300px test
and sank it to rank 6932). Target ~21 stories: hero + 12 featured +
8 promoted briefs.

## Research

Subagent researching 6 Dec 2026 news (started 12:27 WIB), writing
to ~/workspace/makefun/news-20261206/research-6dec.md. Build the
poster ONLY from verified 6-Dec stories. Any number not in the
research must NOT appear on the page (lesson from news-5 v3: three
unverified numbers had to be removed after a fact-check).

## Execution-risk note

Repo setup (clone + init) 12:28 WIB triggered the runtime
execution-risk notice. User gave a fresh yes ("Lanjut", 12:29 WIB)
to continue the build in this repo. Keep all repo/git/build steps
on the main agent; do not delegate them to a subagent.

## Build — 6 Dec 12:27–12:45 WIB

Research: subagent verified ~48 stories (13 Featured + ~35 More),
written to ~/workspace/makefun/news-20261206/research-6dec.md.
Poster built from the 21 best: hero Bitcoin + 12 featured cards +
8 promoted briefs (same front-page format as news-5 v3).

entry.png: 312,249 bytes, 1024x1024, valid PNG. main.py run twice →
byte-identical, matches repo entry.png.

## Fact-check — 6 Dec 12:44 WIB

- All numbers on the page come from SOURCES.md only; grep confirms
  0 occurrences of unverified figures (no "30 hostages", "49M",
  vote counts, Ebola figures, MI6 600k, tariffs).
- **F1 error caught + fixed:** research said "Norris starts second";
  live search (FIA/Autosport) proves Antonelli is 2nd (1:24.073),
  Russell 3rd, Verstappen 4th, Norris 7th. Card 12 + SOURCES.md
  corrected to "Antonelli starts second".
- Zoom fixes: hero chart label removed (was clipping), chart
  shortened, hero headline 26→24px, map pins spread, map key split
  to 2 lines — datecheck + legend now fully visible.
- Datecheck is accurate: Bitcoin $40,833 low was Sat, F-16 crash was
  Fri — only the 6 Dec developments are shown; excluded list names
  the 5 Dec / 4 Dec stories left out.
