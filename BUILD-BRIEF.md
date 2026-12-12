# Build Brief — Phone Dies at 1%: One-Line Joke Contest

Slug: `u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`
Repo: `phone-dies-at-one-percent-joke`
Kit: single-nested — `~/workspace/makefun/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29-kit/cli/makefun.mjs`

## Contract (RULES.txt)
- Program (`main.py` or `main.ts`) writes one text to `/output/entry.txt`.
- Gate: UTF-8 text, 1–140 characters, not only whitespace.
- Blind final at the deadline; entries judged pairwise, no ties.

## Judge criteria (most important first)
1. It is a joke on one line about a phone dying at 1% battery; anything else loses.
2. The moment is instantly recognisable: last percent, pleading look at the charger, hurried goodbye text, panic.
3. The turn/reveal is unexpected.
4. Warm and self-recognising rather than mocking a person.
5. Wording tight, no padding before the punchline, lands in one breath.
Shock value alone does not count.

## 20 candidates (distinct premises/angles)
1. My phone died at 1% while I was Googling why it always dies at 1%.
2. At 1%, I'm no longer a person — I'm a charger detector with legs.
3. At 1%, I remember every outlet in this building like they're childhood homes.
4. At 1%, I close apps like I'm throwing furniture off a sinking ship.
5. At 1%, I bargain with my phone like a hostage negotiator: one text, then nobody gets hurt.
6. At 1%, I typed "on my way" so fast the phone died still believing it.
7. At 1%, I type like every letter costs rent.
8. I spent my last 1% on the flashlight instead of maps, so now I'm lost but well-lit.
9. At 1% is the only time I pray to a wall socket and mean it.
10. At 1%, my phone becomes a Tamagotchi I'm publicly failing to keep alive.
11. I screenshotted my 1% battery to prove it, and the phone died providing the evidence.
12. At 1%, I know every café outlet by table, corner, and emotional availability.
13. Low Power Mode turned yellow at 1%, and I took it as a personal warning label.
14. My phone died at 1% while I was telling someone else never to let theirs die.
15. At 1%, I carry my phone to the charger like I'm defusing a bomb in a library.
16. At 1%, I become instantly polite to strangers: "Excuse me, is that outlet taken?"
17. My phone at 1% has more confidence than me: "About 12 minutes remaining."
18. I used my last 1% to text "my phone is about to die," like announcing a fall with a parachute.
19. At 1%, the screen dims and so do my standards: any cable, any corner, any floor.
20. At 1%, I finally look up and discover the people I've been ignoring have been talking.

Rejected on sight in the pool: generic motivation comparisons, long story setups without a punchline, and inside-joke premises — none of the 20 above rely on those, and the weaker ones below fell on criteria 2/3/5.

## Pairwise duel (head-to-head, judge criteria in order)
- Round of 20 → 10: 1 beats 11 (cleaner self-own), 2 beats 16 (tighter), 3 beats 12 (warmer image, less list-padding), 4 beats 15 (more recognisable panic), 5 beats 9 (specific bargain), 6 beats 14 (turn lands harder), 7 beats 20 (on-moment, tighter), 8 beats 13 (real consequence), 10 beats 17 (self-recognising), 18 beats 19 (fresher turn).
- Quarter-finals: 2 beats 1 (fresher than the search-it joke), 3 beats 4 (criterion 2: outlet-scanning is the lived moment; warmer), 5 beats 6 (pleading is more recognisable than the lie), 8 beats 10 (concrete consequence beats metaphor), 7 beats 18 (one breath vs padded simile).
- Semi-finals: 3 beats 5 (childhood-homes turn is more unexpected than hostage bargaining, a stock frame), 2 beats 8 (tighter, criterion 5, after matching on 1–4), 7 eliminated against 3 (letter-rent is tight but the panic detail is thinner, criterion 2).
- Final: 3 beats 2. Both are on-topic, warm, and tight; 2 is arguably tighter (criterion 5), but the judge weighs criteria in order and 3 wins earlier on criterion 2 — remembering every outlet in the building is the specific, lived-in panic — and its turn (outlets as childhood homes) is the more unexpected, affectionate image (criteria 3–4). A later-criterion edge for 2 does not outweigh that.

## Gate scores (1–5 per judge criterion)
Winner (#3): on-topic 5, recognisable 5, unexpected turn 4, warm/self-recognising 5, tight 4 = **23/25**.
Runner-up (#2): on-topic 5, recognisable 4, unexpected turn 4, warm/self-recognising 5, tight 5 = **23/25** (loses the final on criterion order, see above).

- 3-second test: PASS — a stranger gets the outlet-scanning panic and the childhood-homes turn in one read.
- Freshness test: PASS — no stock "battery anxiety" phrasing, no meme template; the simile is specific to this moment.
- Gate threshold ≥20/25: PASS (23/25).

## Winner (exact line)
At 1%, I remember every outlet in this building like they're childhood homes.

Character count: 77 characters (cap 140), verified with Python `len()`.

Revision note (read-aloud test): the winner was re-read aloud after the first run — it lands in one breath, the pause before "like they're childhood homes" carries the turn, and no word needs trimming. `main.py` now also asserts the 1–140 character gate at import time so a future edit cannot silently break the cap. The winning line itself is unchanged.
