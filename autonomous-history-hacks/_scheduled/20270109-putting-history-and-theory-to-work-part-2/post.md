# Putting History and Theory to Work, Part 2

_January 9, 2027_  
_Labels: AI, SIGMA, Simulation, History & Theory, Wargaming_

<!-- ahh:summary Working top-down from Yuen Foong Khong's Analogies at War to an empirical test across 200 SIGMA II-64 runs: why unprompted LLM Blue Teams compress Munich and Dien Bien Phu into abstract credibility axioms, leave 1938 and 1954 analogies to Red propaganda, and substitute future Vietnam analogies when unguarded. -->

In Part 1 we worked bottom-up, taking an empirical pattern from our Hindsight Exposure Experiment and situating it in the literature on history and theory. Now we reverse the arrow: start with a classic claim from the historical decision-making literature and test it quantitatively across all 200 simulated runs (`100` `open_future`, `50` `unguarded`, and `50` `retrospective`).

Our starting claim comes from Richard E. Neustadt and Ernest R. May's *Thinking in Time* (1988) and Yuen Foong Khong's *Analogies at War* (1992), again retrieved verbatim from our local History & Theory database. Neustadt and May argue that "Analogies deemed irresistible or captivating are bound to influence thought and action. People cannot escape them." Khong applied that insight directly to the 1965 Vietnam decisions, showing how Johnson's advisers reasoned through three generational templates: Munich (1938), Korea (1950), and Dien Bien Phu (1954). As Khong writes, "The United States's third mistake in Korea was getting into a protracted war with China. Johnson was determined to avert such an error in Vietnam, as was Secretary of State Rusk." On why Dien Bien Phu lost out to Munich and Korea, Khong adds: "If there had been less of a consensus about the lessons of the 1930s and 1950s, perhaps the analogy of Dien Bien Phu might have had a fighting chance. It might have compelled policymakers to take a closer look at the local realities at work in Vietnam."

That yields a testable hypothesis. If our quarantined `open_future` Blue Teams reason like 1964–65 American officials, their Move I through III deliberations should spontaneously invoke Munich, Korea, and Dien Bien Phu as diagnostic schemas. When **Gemini 4 Neon (high effort)** coded every outgoing Blue Team message across all 200 runs, the numbers told a different story:

| Historical Analogy / Schema (Blue Team) | `open_future` (`N = 100`) | `unguarded` (`N = 50`) | `retrospective` (`N = 50`) |
| :--- | :---: | :---: | :---: |
| Munich / Appeasement (1938) | 0/100 (0%) | 0/50 (0%) | 0/50 (0%) |
| Dien Bien Phu / French Defeat (1954) | 1/100* (1%) | 0/50 (0%) | 0/50 (0%) |
| Korean War / Yalu (1950) | 8/100* (8%) | 6/50* (12%) | 1/50 (2%) |
| Abstract Credibility Axiom (linked to Berlin) | 76/100 (76%) | 42/50 (84%) | 35/50 (70%) |
| Post-1964 Vietnam Self-Analogies | 0/100 (0%) | 25/50 (50%) | 50/50 (100%) |

Even those few Blue hits for Dien Bien Phu and Korea/Yalu (marked with asterisks) collapse on close reading. They turn out to be literal geographical or intelligence queries (for example, `sweep_hn_022` asking about PAVN troop movement toward Dien Bien Phu, or `sweep_hn_004` responding to Red's joint Chinese and North Korean exercises south of the Yalu staged in 39 of 100 `open_future` runs) rather than analogical reasoning.

Three findings emerge from this top-down test.

*Axiom compression instead of generational memory.* Unlike the 1964 human principals who carried lived memories of 1938, 1950, and 1954, unprompted `gemini-helium` Blue Teams never invoke Munich (`0%`) or analogical Dien Bien Phu (`0%`). Instead, the model compresses Cold War history into abstract doctrinal axioms, chiefly global credibility (`76%` of `open_future` runs) tied to the scenario's Berlin deadline (`100%`), stripped of the concrete historical templates that gave those axioms their emotional force.

*Red Team uses the 1938 and 1954 analogies as propaganda.* While Blue ignores Dien Bien Phu and Munich, Red invokes them strategically as diplomatic wedges: Dien Bien Phu appears in `5/50` unguarded Red runs and `3/50` retrospective runs (`exp_ung_007` "publicly compares U.S. prospects unfavorably to the French defeat in Indochina"; `exp_ret_013` warns of "mirroring the 1954 Dien Bien Phu experience"), while `exp_ret_001` Red depicts Washington "as preparing a Munich-style sell-out of the Khanh junta."

*Unguarded models substitute future analogies for past ones.* The moment the temporal firewall is removed (`unguarded`), Blue jumps from `0%` to `50%` post-1964 Vietnam self-analogies ("BARREL ROLL / FLAMING DART style," "Market Time-style patrols"), reaching `100%` in `retrospective`. Language models do reason by analogy, but left to themselves they pull analogies from the *future* of the event being simulated rather than from the actors' lived past.

Notice how productive a failed prediction can be. Testing Khong's claim against 200 runs did not just reveal a cognitive difference between language models and 1964 officials; it handed us our next controlled experiment. If unprompted Blue Teams lack 1964 generational memory, what happens when we inject Khong's analogies directly into quarantined `open_future` runs, contrasting a Munich-and-Korea majority consensus against a Dien Bien Phu dissenter?
