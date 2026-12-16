"""The 3 A.M. Outage Status Page: one calm line (<=140 characters).

Judge order: (1) names the 3 A.M. outage/status page, (2) reader
understands production is down yet stays steady, (3) humor particular
to a 3 A.M. outage, (4) lands in one breath, (5) honest and useful
about what is known/done, never pretending the fix is already in.
A line calm only because it says nothing useful has not done the job.

Sixteen candidates were drafted and run pairwise against that order
(each pair: first criterion where they differ decides, unless a later
one differs by much more):

 1  3 a.m. status: production is down, we're awake so you don't have
    to be-on it, no data lost, next update in 20.
 2  Production picked 3 a.m. to lie down; we're up, it's contained,
    your data's safe, and we'll update every 20 minutes.
 3  3 a.m.: prod is down, coffee's up, we're on the fix-nothing
    lost, nothing to do on your end, next update in 20.
 4  Yes, it's down; no, it's not you. It's 3 a.m., we're on it,
    data's safe, and refreshing won't hurt-much. Update in 20.
 5  3 a.m. outage: production is napping without permission; we're
    waking it gently, data intact, next update in 20 minutes.
 6  Prod is down at 3 a.m.; the humans are up, the data is safe,
    the cause is cornered-next honest update in 20 minutes.
 7  3 a.m. status: down, not doomed. We're on it, your data's
    safe, go back to sleep-next update in 20 minutes.
 8  Production is down; at 3 a.m. that's our problem, not yours.
    We're fixing it, data's safe, next update in 20.
 9  3 a.m.: prod fell over, we caught the data, we're lifting it
    now-no action needed, next update in 20 minutes.
10  Outage at 3 a.m.: we're awake, caffeinated, and on it; prod is
    down, your data isn't, next update in 20 minutes.
11  3 a.m. status: prod's down, we're up. Data safe, cause hunted,
    no fix faked-next update in 20 minutes, go sleep.
12  Production chose 3 a.m. for drama; we're choosing calm-down
    now, data safe, team on it, next update in 20 minutes.
13  3 a.m.: yes down, no panic. The pager woke us, not your
    data-it's safe; we're on the fix, update in 20 minutes.
14  Status, 3 a.m.: prod is down and so is our sleep schedule;
    data's safe, we're on it, next update in 20 minutes.
15  3 a.m. outage: the site is asleep, we are very much not. Data
    safe, fix underway, next update in 20 minutes.
16  Prod is down at 3 a.m.; breathe-we're already breathing into a
    paper bag for both of us. Data safe, update in 20.

Pairwise notes (losers and why):
- 16 loses on (2): the paper-bag panic image alarms more than it
  steadies, however funny.
- 6 loses on (5): "cause is cornered" claims knowledge a status
  page may not have; honesty is explicit in the brief.
- 5 and 9 lose on (3): napping/fell-over are generic cute, and
  "waking it gently" says nothing about data or next update timing
  as sharply as the finalists.
- 2, 12 lose on (4): personifying production costs a clause before
  the useful facts arrive; the point lands late.
- 4 is funny (refreshing) but loses on (2)/(5): it invites the
  reader to keep refreshing instead of standing down, and never
  says when the next update comes as plainly.
- 8 is steady but loses on (3): "our problem, not yours" is a
  generic reassurance with no 3 A.M.-specific laugh.
- 1, 3, 13, 14 reach the semifinals: awake/coffee/pager/sleep
  schedule are the particular-to-3-A.M. jokes. 14's sleep-schedule
  gag is strong but "prod" is insider shorthand a nervous customer
  may not parse, and it never tells the reader to stand down.
- 7 ("down, not doomed") is the most quotable, but loses the final
  on (3) and (5): the laugh is thinner and "on it" is vaguer than
  naming who is up and what happens next.
- 10 and 15 are the other finalists: caffeinated contrast and
  site-asleep/we-are-not. Both lack an explicit honesty beat.
- 11 contributes the winning honesty beat, "no fix faked", which
  answers criterion (5) in three words and is itself funny.
"""

import os

# Final polish, after re-running the four semifinalists (7, 10, 11,
# 15) against each other and against hybrids of their best beats.
# The hybrid below beat every parent candidate head to head:
# - vs 15 (site asleep / we are not): same up-vs-down contrast, but
#   "pager worked" is the sharper, engineer-true 3 A.M. joke, and
#   "production's down" names the outage more plainly than "the
#   site is asleep" for a nervous customer (criteria 1-3).
# - vs 7 (down, not doomed): keeps the stand-down instruction
#   ("You sleep") while adding who is awake, the data status, the
#   honesty beat and the update cadence (criteria 3 and 5).
# - vs 10 (caffeinated): keeps the caffeine, drops the vaguer
#   "we're awake" for the pager, and ends on the reader, not us.
# - vs 11 (no fix faked): keeps that exact honesty beat, spells
#   "production" out for customers, and trades "cause hunted"
#   (a claim we may not know) for the pager gag we do know.
# Every clause earns its place: hour + outage named, pager joke,
# team up and on it, data safe, no pretend fix, reader told to
# sleep, next update promised. One breath, 119 characters.
LINE = (
    "3 a.m.: production's down, pager worked—we're up, caffeinated, "
    "on it, data safe, no fix faked. You sleep; update in 20."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
