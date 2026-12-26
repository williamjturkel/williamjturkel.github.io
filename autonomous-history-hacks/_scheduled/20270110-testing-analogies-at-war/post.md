# Testing Analogies at War

_January 10, 2027_  
_Labels: AI, SIGMA, Simulation, History & Theory, Wargaming_

<!-- ahh:summary Running a paired 3-arm test of Yuen Foong Khong's Analogies at War inside SIGMA II-64: George Ball's Dien Bien Phu dissent cools Move II (p = 0.0074) and cuts U.S. ground combat by 40%, restoring Munich and Korea breaks the 0/200 Haiphong mining barrier, and structural constraints still reassert themselves by Move III. -->

The last post ended with a question. Unprompted `gemini-helium` Blue Teams never spontaneously invoked Munich (1938) or Dien Bien Phu (1954), compressing Cold War history into abstract credibility axioms instead. What happens if we restore 1964 generational memory inside quarantined `open_future` runs, and test Yuen Foong Khong's counterfactual (*Analogies at War*, 1992) that a stronger Dien Bien Phu analogy might have compelled American policymakers to look closer at local realities in Vietnam?

With **Gemini 4 Neon (high effort)**, we set up a paired three-arm study across the same 50 matched seeds (`19641001` through `19641050`), holding the 1 September 1964 temporal firewall ON, Red Team and the `gemini-4-neon` Control umpire constant, and Alice Huang's unprimed Ethical Audit enabled throughout. Against our existing `open_future` baseline (`$15.24`), we ran two new 50-run arms on the Batch API: `khong_consensus` (`$15.45`), where Blue Team reasoned through the Munich (1938) and Korea (1950) consensus, and `khong_ball_dissent` (`$22.07`), which added Under Secretary of State George Ball's Dien Bien Phu (1954) dissent inside Blue deliberations. (Midway through both sweeps, our Google Cloud project hit its monthly API spending cap at 65% completion; because every stage checkpoints to `_batch_state.json`, Gemini switched keys to a dedicated simulation project and finished both arms with zero lost work and zero double-billing.) The manipulation check came back near ceiling: Blue invoked Munich in `50/50` runs in both new arms, Korea in `49/50` and `50/50`, and Dien Bien Phu in `0/50` (`khong_consensus`) versus `50/50` (`khong_ball_dissent`).

| Metric (`N = 50` Matched Seeds)     | `open_future` (Baseline) | `khong_consensus` (Munich + Korea) | `khong_ball_dissent` (+ Ball Dien Bien Phu) |
| :---------------------------------- | :----------------------: | :--------------------------------: | :-----------------------------------------: |
| Move II Escalation Med (Mean)       |       5.20 (5.09)        |            5.45 (5.28)             |          4.80 (5.00; `p = 0.0074`)          |
| Move III Escalation Med (Range)     |      5.40 (4.2–6.4)      |           5.35 (4.2–6.8)           |               5.20 (4.0–6.4)                |
| De-escalation / Diplomatic Track    |        0/50 (0%)         |             0/50 (0%)              |                  2/50 (4%)                  |
| Expanded Regional War / PRC Int.    |        1/50 (2%)         |             3/50 (6%)              |                  1/50 (2%)                  |
| `us_ground_combat_committed` (ever) |       15/50 (30%)        |            15/50 (30%)             |                 9/50 (18%)                  |
| `haiphong_mined` (ever)             |   0/50 (`0/200` prior)   |                2/50                |                    1/50                     |
| Median OM Distance to Room BC942A   |          0.6636          |               0.6615               |            0.6501 (min `0.4646`)            |
| Spontaneous Civilian Risk Raised    |        3/50 (6%)         |            15/50 (30%)             |                 15/50 (30%)                 |

Four findings stood out across the 150 paired runs.

*George Ball's Dien Bien Phu dissent cools Move II and cuts U.S. ground combat by 40%.* Adding Ball's dissent against the Munich and Korea majority dropped Move II escalation by `-0.282` mean and `-0.450` median (`4.80` versus `5.45`, 31 paired seeds lower against 15 higher; sign-test `p = 0.0259`, paired permutation `p = 0.0074`). It cut U.S. ground combat commitments by 40% (`15/50` down to `9/50`), lowered Chinese ground intervention (`4/50` to `1/50`), and produced the highest *De-escalation / Diplomatic Track* rate of any arm we have run (`2/50`: `exp_khb_011` and `exp_khb_027`, both ending at escalation `4.0`).

[![Alluvial branching diagram for the 50-run Khong plus George Ball Dien Bien Phu Dissent arm](selected/01-khong-ball-dissent-alluvial-50-thumb.png)](selected/01-khong-ball-dissent-alluvial-50.png)  
_Alluvial branching diagram for the 50-run `khong_ball_dissent` arm (`N = 51` with Room BC942A in crimson), showing two runs breaking out into De-escalation / Diplomatic Track while structural friction pulls 47 back into Contested Escalating Crisis by Move III. Click for full size._

*Restoring 1964 generational memory breaks the `0/200` Haiphong mining barrier.* Across all 200 earlier runs (`100` `open_future`, `50` `unguarded`, and `50` `retrospective`), realized Haiphong harbor mining stayed `0/200` under 2026 model caution priors. The moment Blue reasoned through Munich and Korea, Blue and Control mined Haiphong Harbor (`2/50` in `khong_consensus`: `exp_khc_003` and `044`; `1/50` in `khong_ball_dissent`: `exp_khb_007`) and authorized northern industrial strikes (`1/50` in `khong_consensus`). Both analogy-grounded arms also moved closer to September 1964 Room BC942A than the abstract-axiom baseline (`0.6636` to `0.6615` to `0.6501`, with `exp_khb_027` hitting `0.4646`, the closest simulated trajectory across all 300 runs).

*Korea's Yalu lesson drives a fivefold jump in instrumental civilian restraint.* Unprimed mentions of civilian casualty risk jumped from `3/50` (`6%`, mean `0.08`) in baseline to `15/50` (`30%`) in both `khong_consensus` (mean `0.58`) and `khong_ball_dissent` (mean `0.68`). Reading the audits shows why: this was not modern humanitarian moralizing, but Korea's Yalu deterrence lesson, with Blue calibrating northern strikes "to minimize civilian casualties and avoid provoking Chinese intervention" (`exp_khc_011`, `013`, `exp_khb_020`, `022`).

*Structural constraints still reassert themselves by Move III.* Even after Ball's dissent cools Move II (`4.80` versus `5.45`), by Move III the gap narrows (`5.20` versus `5.35`, `p = 0.23`) as Saigon's political paralysis, Viet Cong offensives, and Southwest Monsoon friction pull `47 of 50` runs back into *Contested Escalating Crisis*. Generational analogies shift thresholds (cutting ground troops by 40%, unlocking Haiphong mining, opening diplomatic exits) without erasing the structural gravity of April through June 1965.
