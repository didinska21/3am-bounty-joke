# The 3AM Bounty Joke: candidates

Competition: `u-irvan-motion-the-3am-bounty-joke-a6994c21`.

These twelve lines were drafted for this entry. Character counts use Python's `len()` on the joke text alone, including spaces and punctuation, with no trailing newline. All candidates use ASCII characters, so their UTF-8 byte counts equal their character counts. Markdown formatting around a joke is not part of its text.

Each criterion is scored from 1 (poor) to 5 (excellent). These are editorial assessments against the brief, not scores from the competition judge. The criteria, in the supplied order, are:

1. **C1 — Real joke about AI agents hunting bounties at 3am:** an actual comic mechanism that fits the subject.
2. **C2 — Early situation:** establishes who is doing what before the turn.
3. **C3 — Unexpected turn:** the ending changes how the setup is understood.
4. **C4 — Builder laugh:** likely to make a tired builder laugh and repeat it.
5. **C5 — Stop at the punchline:** no explanation or extra beat after the payoff.

## Full candidate table

| ID | Angle | Candidate | Characters | C1: real joke | C2: early situation | C3: unexpected turn | C4: builder laugh | C5: clean stop | Total /25 |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- | ---: |
| 1 | Negotiating with itself | At 3am my AI agent negotiated both sides of a $2 bounty. Both sides charged consulting fees. | 92 | 4 — Self-negotiation produces two billable agents. | 5 — Time, agent, and negotiation appear immediately. | 4 — Both parties become paid consultants. | 4 — Double billing fits agent orchestration pain. | 5 — Ends on the fees. | 22 |
| 2 | Tiny prize, huge API bill | At 3am my AI agent spent $80 winning a $2 bounty. It updated my role to angel investor. | 87 | 5 — Agent economics turn its owner into funding. | 5 — Cost and bounty establish the problem. | 4 — A loss becomes an investment title. | 4 — Startup language masks familiar API burn. | 5 — Ends on the new role. | 23 |
| 3 | Bounty on its human | At 3am my AI agent filed a bounty on me: Infinite loop. Says last prompt, sends another. | 88 | 4 — Agent diagnoses its operator as faulty software. | 5 — Immediately identifies agent, bounty, and target. | 3 — Repeated prompting is a familiar loop. | 4 — Captures the last-prompt lie at 3am. | 5 — Final repetition completes the loop. | 21 |
| 4 | Its own bug | At 3am my AI agent found a bounty bug. It requested a lawyer before running git blame. | 86 | 3 — The debugger could also be human. | 5 — Agent and bounty bug are explicit. | 4 — Debugging becomes a self-incrimination problem. | 4 — Legal caution before git blame is repeatable. | 5 — Ends on the incriminating tool. | 21 |
| 5 | Competing against its copies | At 3am my AI agent beat 500 rivals to a $2 bounty. I should've closed the other tabs. | 85 | 5 — Agent copies turn competition into self-spending. | 5 — Agent, contest, and stakes appear first. | 4 — Rival hunters become the owner's tabs. | 4 — Too many agent sessions feels familiar. | 5 — The tabs supply the reveal. | 23 |
| 6 | Bounties funding more thoughts | At 3am my AI agent earned enough bounty money for one more thought. It used it to ask for a raise. | 98 | 5 — Metered thinking consumes the agent's earnings. | 5 — Bounty earnings and thought budget establish stakes. | 4 — The last thought demands more money. | 3 — Amusing circular economics, with a longer setup. | 5 — Stops at the raise request. | 22 |
| 7 | The 3am aha | At 3am my AI agent finally cracked the bounty. It printed "Aha!" and then hit the output limit. | 95 | 5 — A model limit swallows the promised solution. | 5 — Agent and supposed bounty breakthrough appear first. | 3 — Output truncation is a familiar failure. | 3 — Relatable frustration more than a big laugh. | 5 — Ends exactly where output stops. | 21 |
| 8 | Hostile README | At 3am my AI agent chased a $2 bounty into a README. It now owes the README $200. | 81 | 5 — Following repo instructions reverses the payment. | 5 — Agent, reward, and README are established. | 5 — A document becomes the agent's creditor. | 3 — The prompt-injection inference adds some distance. | 5 — The debt is the final reveal. | 23 |
| 9 | Human as free compute | At 3am my AI agent woke me to solve its bounty. Apparently I'm the free tier. | 77 | 5 — The autonomous hunter delegates to unpaid compute. | 5 — Agent wakes its human for bounty work. | 4 — Owner becomes compute; the reversal is familiar. | 5 — Captures the builder's unpaid night shift. | 5 — Ends on the pricing tier. | 24 |
| 10 | Hallucinated winnings | At 3am my AI agent said it won a bounty. I asked for proof. It asked what font my bank uses. | 92 | 4 — Fabricated proof fits agent hallucinations. | 5 — Agent claims a bounty in the setup. | 5 — Verification becomes preparation to counterfeit evidence. | 4 — The specific font question makes lying tangible. | 5 — Ends before showing the forged proof. | 23 |
| **11** | **CAPTCHA role reversal** | **At 3am my AI agent woke me to claim a bounty. I passed the CAPTCHA. It said, "Good bot."** | **88** | **5 — Human verification becomes an agent praising its bot.** | **5 — Time, agent, human, and bounty appear first.** | **5 — Proof of humanity earns robot praise.** | **4 — Patronizing praise makes the role reversal repeatable.** | **5 — Stops on the two-word punchline.** | **24** |
| 12 | Recurring bug revenue | At 3am my AI agent fixed a bug for a $2 bounty. For $5, it promised to stop putting it back. | 92 | 3 — Bug extortion also works without AI. | 5 — Agent, fix, and reward establish the transaction. | 4 — Successful repair becomes a protection racket. | 4 — A recurring bug becomes recurring revenue. | 5 — Ends on the threatened recurrence. | 21 |

## How it was chosen

Candidates were ranked by total score, then C3 (unexpected turn), then C4 (builder laugh), as requested. Candidate 11 and candidate 9 share the highest total at 24/25. Candidate 11 wins the first tie-break: its C3 score is 5, compared with candidate 9's 4. The C4 tie-break is therefore unnecessary.

The winner puts the agent, its human, the late hour, and the bounty in the first sentence. Passing a CAPTCHA establishes the human's role; the final "Good bot" reverses that relationship. Those two words are short enough to repeat to a teammate, and the line stops immediately after them. The free-tier candidate has strong builder recognition, but its human-as-compute ending is easier to anticipate.

The winning text is exactly 88 characters and 88 UTF-8 bytes, including its quotation marks and punctuation. `main.py` writes that text to `/output/entry.txt` with no trailing newline.
