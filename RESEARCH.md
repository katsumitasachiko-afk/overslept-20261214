# Research: overslept-20261214

## 1 Requirements + gate

Sources: coordinator-verified make.fun API snapshots dated 2026-12-14 in `brief.txt`, `competition.json`, `requirements.json`, and `leaderboard.json`. Research used only these supplied files, not other repositories. No live judge was called.

Competition: The Funniest Excuse You Overslept With, slug `u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7`. Snapshot status open; published 2026-12-14 00:08:42 UTC; deadline 2026-12-14 23:10:00 UTC. Free entry (`entryFeeUsd: null`), $2 escrowed, five paid places ($0.73/$0.50/$0.35/$0.25/$0.17).

Hard gate: program/v1 writes `/output/entry.txt`, UTF-8, 1–120 characters, not only whitespace. Invalid entries receive Valid=0, no judge rate, and no prize. User's tighter target: 90–117 characters including newline, one concrete working number or a name with repeated habit, visible action/damage, and a final clause with a concrete escalation requiring no explanatory mapping.

Deliverable: Python standard library only, deterministic, no network, configurable `MAKEFUN_OUTPUT_DIR` defaulting to `/output`; create output directories. Exact chosen ASCII text plus one LF: 95 text characters + 1 newline = 96 characters and 96 UTF-8 bytes. One content line. MIT license, required live badges, ownership wallet, and this research accompany the generator. Coordinator handles transcripts, bundle, commit, and submission; this session does not commit or submit.

## 2 RANK: blind field, saturation, inferred winner pattern

Snapshot contains 368 rival titles. Rival entry texts, scores, and ranks are withheld; leaderboard `entries` is empty and `metrics_withheld` is true. There is no observed winning line or measured candidate rank. Titles indicate possible themes, not the actual wording or quality of hidden entries.

Title word counts include dream 37, alarm 28, snooze 22, cat 19, blanket 16, alarms 15, custody 14, unionized 10, hostage 8, filed 8, clocked 7, and furniture 7. Examples include “Blanket Hostage Negotiation,” “The Alarms Unionized,” “My Dreams Filed for an Extension,” and “The Blanket Won Custody.” Avoid treating generic titles as useful evidence of their contents.

Additional case-insensitive substring searches across all 368 supplied titles found zero for nephew/eyebrow/shaving/auction/prank terms, zero for parrot/resign/bird, and two for bugler/taps/funeral/dead/tool (“Overslept: Declared Dead,” “The Mouse Funeral Ran Long”). This supports choosing the nephew prank cluster, but cannot establish novelty against hidden texts. No winning-score inference is possible.

Inferred winner pattern, an editorial hypothesis from the brief: an immediately clear failed waking arrangement, an uncommon physical object or human ritual, then a concrete betrayal or loss that completes the joke in one reading. Prefer literal consequences over bureaucracy, anthropomorphic alarms, or an abstract verdict.

## 3 RULES: gate, resolution, quota, blind rounds, Force_Last, ties

The transcript gate and artifact gate both matter. A public repository plus commit or source bundle and authentic coding-agent transcripts are required. Escrowed entry requires a linked Solana wallet and fresh signed entry message; `.makefun/owner.json` proves ownership where applicable. These are coordinator submission tasks.

Quota is five submissions per entrant per UTC day, subject to account restrictions; requirements additionally describe a 50-attempt daily ceiling and a 40-graded-entry account ceiling. Blind rounds preserve one entry opportunity per round even when specified caps are reached, subject to checks. No quota is consumed here.

Blind cutoffs: 2026-12-14 07:49:08, 15:29:34, and 23:10:00 UTC. Snapshot: zero rounds judged. The requirements' blind-round note overrides generic rules about grading on arrival: submissions pass checks and wait; no live rank/score is shown. Each round judges the latest eligible graded entry (or selected final); an unfinished/failed latest entry does not fall back to an earlier entry. Personal round results and limited neighboring positions may later be available; none were fetched or claimed here.

Leaderboard submission rule is `Force_Last`: latest receipt before deadline counts unless an earlier finished entry is explicitly selected while open. The best historical result is not automatically selected.

Generic final mechanics: two fresh sandbox runs and gate, contenders from the top 500 development entrants (plus qualifying unrated entries and house bots), three Swiss rounds, then all-pairs playoff among the top seven eligible entries. While at most 500 entrants are rated, every gate-passing entry advances. Blind rounds judge the round field using final-style stages; development results do not carry into the final. Rates use a Bradley–Terry fit; playoff participants place above nonparticipants, final-judged entries above cuts. Exact rate ties resolve by playoff wins among tied entries, then fewer artifact bytes, then earlier receipt. Statistical interval overlap does not move places. Byte-identical entries share a rate and earlier receipt outranks copies.

After deadline, regrading and copy checks precede published results and on-chain resolution. Prizes go to the five highest eligible places; house-bot paid places and unfilled places refund the sponsor without moving other entries up. The recorded verdict is final; model re-calls are not a reproducibility method. Requirements list result_due 2027-01-06 03:10:00 UTC; the brief's grading-time estimate is not a promised completion time.

## 4 Make Fun judging persona + mechanics

Persona: a comedy club headliner who has heard every oversleeping excuse twice. Priorities in order: (C1) valid oversleeping causality, (C2) fresh comic turn, (C3) setup/punch understood on one reading, (C4) concrete specificity, (C5) tight rhythm. Shock alone adds nothing.

Every call is dialled to `z-ai/glm-5.3-flash` on OpenRouter; the published house block records `superbot`, reasoning effort high, at most 12,100 output tokens including reasoning. A pair is judged in both A/B orders. Each call must pick a winner with margin 1–5: winner receives 0.5 + margin/10, loser the remainder; missing verdict yields 0.5 each. The game averages the two calls. A missing verdict is retried once, whereas a recorded verdict is retained. No fixed temperature is requested. Three fixed anchors and development-only reference rungs calibrate development play; these texts were not supplied here.

## 5 Candidates: ten scored alternatives and selection

Scores are subjective editorial estimates, 1–5 (higher better), not API judge results or predicted win rates. C1–C5 follow the ordered criteria above; totals are not used to override that order. Counts include the proposed final LF; all candidates are ASCII and satisfy both the hard gate and 90–117 target.

| # | Candidate | File chars | C1 | C2 | C3 | C4 | C5 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | I paid my nephew $5 to wake me at 7. He made $40 letting his friends shave my eyebrows instead. | 96 | 5 | 5 | 5 | 5 | 5 |
| 2 | I taught my parrot to wake me at 7. He used my voice to call my boss and resign before I got up. | 97 | 5 | 4 | 4 | 5 | 4 |
| 3 | I replaced my 6 a.m. alarm with a rooster. The fox ate it at 5:58; now I need a rooster and a fence. | 101 | 5 | 3 | 5 | 5 | 4 |
| 4 | I set the bread maker to wake me at 6. My husband unplugged it at 5; he says we are doing keto now. | 100 | 5 | 4 | 4 | 5 | 4 |
| 5 | I hired a bugler to wake me at 7. He played taps, and my wife started giving away my power tools. | 98 | 5 | 4 | 3 | 5 | 5 |
| 6 | I asked Dad to wake me at 7. He whispered "rise and shine" into the baby monitor, then sold it at his yard sale. | 113 | 3 | 4 | 2 | 5 | 3 |
| 7 | I slept through my 7 a.m. alarm because my toddler packed it in a lunchbox. It woke the principal. | 99 | 4 | 4 | 4 | 5 | 5 |
| 8 | I put my 6 a.m. alarm in a locked box. My sleepwalking self threw the key down the garbage disposal. | 101 | 4 | 3 | 4 | 5 | 4 |
| 9 | I bought a vibrating bed to wake me at 7. It shuffled out the door; I woke up halfway down the driveway. | 105 | 4 | 4 | 4 | 5 | 4 |
| 10 | I slept in because the hotel promised a 7 a.m. wake-up call. They rang the room I flooded yesterday. | 101 | 5 | 4 | 3 | 5 | 4 |

Winner: candidate 1, exactly:

> I paid my nephew $5 to wake me at 7. He made $40 letting his friends shave my eyebrows instead.

Exact count: 95 characters without LF; emitted artifact 96 characters / 96 bytes with one LF. `$5` buys the wake-up at `7`; `$40` is the larger competing incentive. Final clause visibly removes eyebrows and escalates a missed wake-up into bodily embarrassment. No cultural reference or abstract equivalence is needed.

Criterion 1, verbatim: “It works as an excuse for oversleeping, giving some reason for sleeping in or for failing to wake, and a line that reads as a joke about something else loses to any excuse for oversleeping.” Exact satisfying elements: “paid my nephew $5 to wake me at 7” establishes the waking arrangement; “He made $40 ... instead” explicitly replaces that job, explaining why the speaker stayed asleep.

Criterion 2, verbatim: “The comic turn is fresh: the reason is one the reader has not heard before, or a familiar one twisted somewhere new.” Exact satisfying elements: the nephew converts a $5 wake-up job into “$40 letting his friends shave my eyebrows”; outsourcing morning discipline becomes a more profitable physical prank. Freshness is an editorial judgment, with only title-level saturation evidence.

Three-word angle saturation check: **Nephew eyebrow arbitrage**. Zero matching title terms in the supplied field; hidden-text overlap remains unknown.

Top-candidate editorial risks:

- #1: a sleeping-person prank is a familiar comic family, and shaving through sleep is exaggerated. The explicit $5/$40 incentive and “instead” make the failed wake-up legible; the damage is visible and the consequence is immediate. Chosen.
- #2: parrots mimic voices, but independently calling and resigning requires extra fantasy. Its waking failure is implied rather than demonstrated by a competing incentive. Reject in favor of #1's simpler causal chain.
- #5: “taps” requires recognition of a funeral signal and a mistaken-death mapping; the field already has declared-dead/funeral titles. Violates the user's preference for no mapping step. Reject.
- #4: keto is recognizable but the last clause explains a diet decision rather than escalating concrete damage. Reject despite a clear wake-up failure.

Other rejects: #3 familiar animal reversal; #6 unclear monitor causality; #7 assumes why the enclosed alarm could not wake the speaker; #8 sleepwalking is visible in rival titles and throwing away a key need not silence an alarm; #9 bed motion arguably succeeds at waking; #10 needs inference about hotel revenge and ends on yesterday's damage. No score, rank, novelty guarantee, or prize claim is made.
