# R. Austin Freeman's Unread Diary, Part 2

_January 14, 2027_  
_Labels: AI, History, Cryptography, Detective Fiction, Shorthand_

<!-- ahh:summary How Claude Opus 5.6 broke R. Austin Freeman's century-old shorthand diary on Christmas Day, an interlinear reading of his Sunday 14 January 1923 entry 104 years to the day, independent verification by Gemini 4 Neon, and why the rest of the key stays private. -->

Yesterday I left R. Austin Freeman's 1923 pocket diary still unbroken on Christmas Eve after seventeen rounds of measurement and statistical cryptanalysis with **Gemini 4 Neon (high effort)**. On Christmas morning I opened Claude Code, pointed **Claude Opus 5.6 (high effort)** at the same folder of scans and Gemini's writeups (leaving the January 1–4 holdout page sealed), and watched it take us over the finish line.

Claude began by stepping back from Gemini's ten-symbol transcription and looking straight at the ink. That single move exposed the two quiet assumptions that had trapped all seventeen earlier rounds. First, because Freeman drew Pitman's shapes without shading, we had assumed he also kept Pitman's voiced/unvoiced consonant mergers (`P/B`, `T/D`, `K/G`). In reality he kept roughly eighteen consonants distinct in light-line strokes, separated by subtle differences in slope and curve. Second, our statistical solvers assumed rhotic spelling with every `R` written out, whereas Freeman wrote non-rhotic Southern British English by sound, dropping post-vocalic `R` just as he spoke it.

Once those two assumptions came off, the system snapped into focus. Freeman kept Pitman's graphic machinery (joined consonant strokes, detached vowel marks, a floating `-ing` tick, and short briefs for common words) while assigning his own sound values to the strokes. That is why anyone trained in standard Pitman was immediately misled: the shapes looked familiar, yet the letters were not. One word from the key shows how the system works.

[![Breakdown of one word of R. Austin Freeman's shorthand: m-aw-n-ing equals morning](selected/key-one-word-morning-thumb.png)](selected/key-one-word-morning.png)  
_One word of Freeman's shorthand broken into strokes and detached marks (`m` + `aw` + `n` + `ing` = "morning"), illustrating his non-rhotic spelling and Pitman-style detached vowels. Click for full size._

One hundred and four years to the day after Freeman wrote the entry in Gravesend, here is what that unreadable page from yesterday's post says. (Braces mark uncertain readings; proper names written only in consonants remain the hardest part of any phonetic shorthand.)

[![Interlinear gloss deciphering R. Austin Freeman's diary entry for Sunday 14 January 1923](selected/14-january-after-thumb.png)](selected/14-january-after.png)  
_Interlinear reading of R. Austin Freeman's pocket diary entry for Sunday 14 January 1923, published on January 14, 2027. Click for full size._

To keep ourselves honest, I handed only Claude's key back to **Gemini 4 Neon (high effort)** in strict isolation, with no access to Claude's transcripts and with January 1–4 still sealed. Applying the key mechanically to Gemini's own pre-existing transcription beat all 10,000 random permutations (`p < 0.0001`), and reading cold from the raw scans produced coherent English matching Freeman's life and work. Even the repeated Monday pen-slip we had puzzled over on Christmas Eve suddenly made complete motor sense once we knew the sounds behind the strokes.

This single quiet Sunday entry and one sample word are all I am going to show here. I have no interest in publishing enough of the key or the diary to let anyone scoop David Chapman, who holds Freeman's diaries and knows his life far better than I do. That also explains Tuesday's detour into cryptographic timestamping: on Christmas afternoon, before sharing the illustrated key privately, I sealed a copy inside that modern *pli cacheté* anchored to Bitcoin block `981595`. Sometimes the best part of working with frontier models on a century-old puzzle is knowing when to hand the findings to the scholar who can make the most of them.
