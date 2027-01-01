# Fire in the Lake, Part 4

_January 21, 2027_  
_Labels: AI, Wargaming, Vietnam War, Simulation, Historiography_

<!-- ahh:summary Compiling Fire in the Lake's 2014 and 2018 Non-Player Flowchart Bots into executable Python and auditing them across 400 randomized board states: the 2014-to-2018 kinetic escalation drift, the human-only backstab artifact, and three presidential policies as a finite-state machine. -->

To explore the orthogonal gap between solitaire bot engineering and historiography, I asked **Gemini 4 Neon (high effort)** whether our source collection held enough open-access material to run a real experimental audit of the bots without touching any privately purchased game components. It did. GMT Games' openly posted 2014 (1st Edition) and 2018 (2nd Edition) rulebooks spell out every branch, condition, tie-breaker, and Commitment rule for all four Non-Player Flowchart Bots, alongside Örjan Ariander's candid *Non-Player Design* essay in the 2nd Edition Playbook.

Gemini translated both editions' flowcharts into executable Python and audited them across 16 historical vignettes and 400 randomized Vietnam board states. Treating the flowcharts as inspectable algorithmic theories of historical faction behavior turned up three patterns that rarely show up in qualitative reviews.

*The 2014 to 2018 kinetic escalation drift.* Running the exact same 400 board states through 1st Edition and 2nd Edition revealed a large shift in how the rules represent violence and historical contingency.

| Faction Bot | 2014 (1st Ed.) Top Operations | 2018 (2nd Ed.) Top Operations | Algorithmic Shift |
| :--- | :--- | :--- | :--- |
| VC | `Event` 47.5%, `Terror` 30.2%, `Rally` 19.8% | `Terror` 70.2%, `Event` 14.5%, `Rally` 13.2% | `Terror` more than doubled (`+40.0` pts) |
| NVA | `Event` 48.2%, `Attack` 30.0%, `Rally` 14.0% | `Attack` 44.0%, `Event` 28.0%, `Rally` 19.8% | `Attack` moved ahead of `Event`; VC takeovers quadrupled |
| US | `Event` 46.8%, `Assault` 33.5%, `Sweep` 13.2% | `Assault` 58.2%, `Sweep` 24.2%, `Event` 10.8% | Kinetic ops (`Assault + Sweep`) surged `46.7% → 82.4%` |
| ARVN | `Event` 48.0%, `Train` 45.0%, `Pass` 4.0% | `Event` 48.8%, `Train` 44.0%, `Pass` 4.2% | Lone Event-first holdout in 2nd Edition |

In 2nd Edition, VC `Terror` more than doubled because the flowchart moved `Terror` ahead of `Event` and let the bot sacrifice its last underground guerrilla at a Base in Support spaces. American kinetic operations (`Assault` plus `Sweep`) jumped from 46.7% to 82.4%, preempting historical Events in 40% of all board states. Saigon stayed the lone faction still driven by Events first. Meanwhile, switching Commitment from 2014 (returning US troop casualties to `Available`) to 2018's `Rotation` rule (returning casualties to the map) flipped mean American victory points across 2,000 trials from `+0.65` to `-4.11`, a `4.76` VP reversal closing the perverse exploit that had rewarded heavy American losses.

*The 'human-only backstab' artifact.* In his Playbook essay, Ariander notes that bots were tuned to backstab human allies so a player cannot ride to victory on a bot's shoulders, while bots do not backstab bot allies. Testing paired identical board states (`Ally = Bot` versus `Ally = Human`, 2,000 trials each) shows how a gameplay-balance rule rewrites the war's political model. When Washington is bot-controlled, ARVN runs `Train + Transport` 100% of the time and refuses to drop Passive Support to Neutral; flip Washington's chair to a human player and ARVN runs `Train + Govern` 100% of the time, siphoning Aid into Patronage and wrecking Support. American anti-corruption audits of Saigon (`0% → 100%`) and VC pushback against NVA control (`0% → 91.5%`) likewise switch on only when a human sits in the partner's seat. By contrast, Hanoi's takeover of VC bases through `Infiltrate` is hardcoded at 100% unconditionally, regardless of whether the VC player is human or bot.

*Three Presidents as a finite-state machine.* Design Note `8.8.1` cautions that the US Bot's `JFK`, `LBJ`, and `Nixon` policy labels represent competing American strategies rather than individual biographies. Feeding identical board states into all three modes (`1,000` trials each) isolates three distinct operational doctrines on collateral civilian harm and Cold War neutrality: `JFK` avoids both collateral Support loss and cross-border incursions (`0%` / `0%`), `LBJ` launches Air Strikes that accept collateral Support loss (`100%` / `0%`), and `Nixon` avoids collateral Support loss while pushing into Laos and Cambodia (`0%` / `100%`). Across Coup rounds, the rulebook's die-roll table forms an exact Markov drift from `LBJ` (`100%` down to `16.7%`) toward `Nixon` (`0%` up to `66.7%`), with `JFK` fixed as a `16.7%` advisory attractor.

Auditing the flowcharts alone was already illuminating, and it set up a natural next test: pitting those deterministic bots head-to-head against LLM historical personas and running 2,500 simulated 1968–1972 campaigns.
