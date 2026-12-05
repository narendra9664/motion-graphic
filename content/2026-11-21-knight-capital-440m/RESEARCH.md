# RESEARCH.md · Knight Capital, 1 August 2012

Dark-story reel #1 · researched 22 Nov 2026 · status: **Gate 1, awaiting approval**

## Sources (5 distinct; 2 primary)

| # | Source | Type | URL | Used for |
|---|---|---|---|---|
| S1 | **SEC Order, Release No. 70694 / Admin. Proceeding File No. 3-15570**, *In the Matter of Knight Capital Americas LLC*, 16 Oct 2013 | **Primary** (regulator's findings; Knight settled without admitting or denying) | https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf | Mechanism, servers, flag, emails, counts, positions, loss, fine |
| S2 | **Knight Capital Group press release, 2 Aug 2012** (Form 8-K Exhibit 99.1 on EDGAR) | **Primary** (company statement) | https://www.sec.gov/Archives/edgar/data/1060749/000119312512332176/d391111dex991.htm | $440M realized pre-tax loss, "capital base … severely impacted" |
| S3 | *Los Angeles Times*, "Glitch prompts NYSE to cancel some trades in six firms' shares", 1 Aug 2012 | Contemporaneous news | https://www.latimes.com/business/la-xpm-2012-aug-01-la-fi-nyse-glitch-20120802-story.html | NYSE: "irregular trading" in 148 stocks; trades busted in 6 |
| S4 | *Reuters*, "Knight Capital gets $400 million rescue, shares tumble", 6 Aug 2012 (also CNBC, NYT DealBook 5–6 Aug) | Contemporaneous news | https://www.reuters.com/article/world/uk/knight-capital-gets-400-million-rescue-shares-tumble-idUSBRE8750HT/ | $400M rescue led by Jefferies; shares closed $3.07 (−24.2%) on 6 Aug |
| S5 | *Business Insider*, "Knight Capital Is Facing a $440 Million Loss…", 2 Aug 2012 | Contemporaneous news | https://www.businessinsider.com/knight-capital-is-facing-a-440-million-loss-after-yesterdays-trading-glitch-2012-8 | Knight shares opened 53 % lower on 2 Aug |

## Layer 1 · Primary records and artifacts (verbatim where quoted)

From **S1 (SEC Order 34-70694)**:
- ¶1: "While processing **212 small retail orders** … SMARS routed millions of orders into the market over a **45-minute period**, and obtained **over 4 million executions in 154 stocks for more than 397 million shares**."
- ¶1 / ¶17: net long **≈ $3.5 billion in 80 stocks**, net short **≈ $3.15 billion in 74 stocks**; "Knight lost **over $460 million**."
- ¶11: Knight's trading "generally represented approximately **ten percent** of all trading in listed U.S. equity securities."
- ¶13: the new Retail Liquidity Program (RLP) code "**repurposed a flag** that was formerly used to activate the **Power Peg** code." Power Peg was unused but "remained present and callable."
- ¶14: Knight stopped using Power Peg in **2003**; in **2005** it moved the "cumulative quantity" (fill-counting) function and "**did not retest** the Power Peg code."
- ¶15: deployment began **27 July 2012**, "in stages … on successive days." "One of Knight's technicians **did not copy the new code to one of the eight SMARS computer servers**." No second-technician review; "Knight had **no written procedures** that required such a review."
- ¶16: orders with the repurposed flag sent to the eighth server "triggered the defective Power Peg code"; it "continuously sent child orders … **without regard to the number of share executions** Knight had already received."
- ¶19: from "approximately **8:01 a.m. ET**", an internal system emailed "BNET rejects" reading **"Power Peg disabled."** "Knight's system sent **97** of these e-mail messages … before the **9:30 a.m.** market open." They were not designed as alerts, and personnel "generally did not review them."
- ¶25: risk tool **PMON** "relied entirely on human monitoring and did not generate automated alerts."
- ¶27: "In one of its attempts to address the problem, Knight **uninstalled the new RLP code from the seven servers** where it had been deployed correctly. This action **worsened the problem**, causing additional incoming parent orders to activate the Power Peg code that was present on those servers."
- ¶41: "a written procedure requiring a **simple double-check** of the deployment … could have identified that a server had been missed and averted the events of August 1."
- §IV.C: civil penalty **$12,000,000**.
- ¶11: Knight Capital Group combined with GETCO on **1 July 2013** to form KCG Holdings.

From **S2 (Knight, 2 Aug 2012)**: "Knight has traded out of its entire erroneous trade position, which has resulted in a **realized pre-tax loss of approximately $440 million**. Although the company's capital base has been **severely impacted** …"

## Layer 2 · The unheard angle

Mainstream retellings say "a typo" or "one bad line of code." The record says something darker and more human:
1. **The machine warned them.** 97 emails saying "Power Peg disabled" arrived from 8:01 a.m., 89 minutes before the open. Nobody read them, because they were never meant to be alarms.
2. **The fix spread the disease.** Rolling back the *good* code on seven servers woke the dead code on all of them (S1 ¶27).
3. **The bomb was nine years old.** Power Peg was abandoned in 2003 and silently broken in 2005, when its fill-counter was moved and never retested (¶14). The 2012 deployment only armed it.
4. **One missing double-check.** The SEC itself says a simple second check would have averted it (¶41).

## Layer 3 · Timeline of escalation

| When | What | Source |
|---|---|---|
| 2003 | Knight stops using Power Peg; code left on production servers | S1 ¶14, ¶41 |
| 2005 | Fill-counting function moved; Power Peg not retested | S1 ¶14 |
| 27 Jul 2012 → | New RLP code deployed server by server; server 8 is skipped | S1 ¶15 |
| 1 Aug, ~8:01 a.m. ET | First "Power Peg disabled" email; 97 before the open | S1 ¶19 |
| 1 Aug, 9:30 a.m. ET | Market opens; 212 parent orders hit server 8 | S1 ¶1, ¶16 |
| ~45 minutes | 4 M executions, 397 M shares, 154 stocks; rollback spreads the fault to all 8 servers | S1 ¶17, ¶27 |
| 1 Aug | NYSE flags "irregular trading" in 148 stocks; busts trades in 6 | S3 |
| 2 Aug | Knight: ≈ $440 M realized pre-tax loss; shares open 53 % lower | S2, S5 |
| 5–6 Aug | ≈ $400 M rescue led by Jefferies | S4 |
| 1 Jul 2013 | Knight + GETCO → KCG Holdings | S1 ¶11 |
| 16 Oct 2013 | SEC order, $12 M penalty; final loss "over $460 million" | S1 |

## Layer 4 · Fact-check and myth filter

| Claim seen online | Verdict |
|---|---|
| "It was a typo" | **Myth.** No typo in the record: a skipped server, a repurposed flag and dead, untested code (S1 ¶13–16). |
| "One line of code" | **Simplification.** It was a dormant feature (Power Peg) plus a reused flag; no source isolates a single line. Don't say "one line." |
| "$440 million" vs "$460 million" | **Both true, different dates.** $440 M is Knight's 2 Aug estimate (S2); "over $460 million" is the SEC's final figure (S1). The script uses $460 M as the loss and keeps "$440 M" only if you want it in the title. |
| Exact stop time "10:15 a.m." / "NYSE called at 9:34" / "SMARS shut at 9:58" | **Unverified.** These come from secondary case studies and disagree with each other; the SEC gives only "approximately 45 minutes." The script states the 9:30 open and ~45 minutes only. |
| "Knight went bankrupt" | **False.** A $400 M rescue kept it trading (S4); it merged into KCG in 2013 (S1 ¶11). |
| "A rogue/careless engineer" | **Unfair and unsupported.** The SEC blames missing procedures (no second review, no written deployment process), not a named person. The technician stays anonymous and ungendered. |

## Layer 5 · Visual proof inventory (on-screen artifacts)

1. **"Power Peg disabled"** + **97** emails, **8:01 a.m.** → terminal card / inbox stack (S1 ¶19)
2. **8 servers, 1 skipped** → server rack diagram, slot 8 crimson (S1 ¶15)
3. **212 orders → 4,000,000 executions → 397,000,000 shares, 154 stocks** → MotionPath serpentine order-routing diagram with counters (S1 ¶1, ¶17)
4. **$3.5 B long / $3.15 B short** → split ledger, evidence-grid shock cut (S1 ¶17)
5. **Verbatim:** "did not copy the new code to one of the eight SMARS computer servers" → redacted SEC document card (S1 ¶15)
6. **Verbatim:** "This action worsened the problem" → contrast-flip stamp (S1 ¶27)
7. **Release No. 70694 · File No. 3-15570 · $12,000,000** → forensic mono footer (S1)

## Recommendation on the title

"The $440 Million **Typo**" repeats the myth our own research disproves. Stronger and accurate options:
- **"The Ghost on Server 8"**
- **"97 Warnings Nobody Read"**
- "The $460 Million Switch Nobody Turned Off"

The Knight story stays the pick: it already has the darkest primary-source anomaly (the warning emails and the fix that spread the fault), so there's no need to switch topics.
