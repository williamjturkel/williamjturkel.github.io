# Typing Shorthand to an AI, Part 3

_January 17, 2027_  
_Labels: AI, Shorthand, Interfaces, Omarchy, History_

<!-- ahh:summary Building the 1924 Dearborn Speedwriting floating keyboard on Omarchy: a sub-millisecond Viterbi decoder, bidirectional Compose with live rule explanations, a toggleable 1924 crib sheet, and built-in Read and Quiz spaced-repetition trainers. -->

With the 1930 dictionary and the 2026 Neo-Dearborn supplement unified into a single precompiled index (27,892 outlines, loading in about 127 milliseconds), **Gemini 4 Neon (high effort)** built the keyboard itself as a floating GTK4 popup on Omarchy, bound to `SUPER + SHIFT + K` in Hyprland. A Viterbi context decoder resolves whole sentences in under a millisecond and injects the decoded English straight into whichever terminal or browser prompt has focus using `wtype` (stopping short of pressing Return so you can always glance at your prompt before sending it).

A shorthand interface is useless if it demands months of study before you can send a single message, so we designed the `Compose` tab for Day-1 use. In mixed mode (toggled against strict 1924 with `Ctrl+M`), any ordinary English word you type passes straight through untouched. You can start with ten single-key brief forms and a couple of suffix operators while typing everything else normally, and prefixing any token with a backslash (`\Bill`, `\LOL`, `\rclone`) escapes everything up to the next space so proper names, acronyms, and shell commands stay verbatim.

[![DEARBORN 1924 floating GTK4 Compose tab in 1924 Paper theme showing live English to shorthand encoding, rule breakdown, and keyboard crib sheet](selected/01-dearborn-1924-compose-thumb.png)](selected/01-dearborn-1924-compose.png)  
_The `Compose` tab in the `1924 Paper` theme: typing ordinary English in the lower box generates authentic 1924 Speedwriting outlines above (`54% saved` in `0.93 ms`), explains each operator rule (`shorthand → Z-`), and keeps the keyboard crib sheet a keypress away (`F1`). Click for full size._

The nicest usability surprise turned out to be making `Compose` bidirectional. Normally you type Speedwriting in the top box and watch decoded English resolve below (tapping `Tab` or `Alt+1` through `Alt+6` to swap any highlighted ambiguous word). Pressing `Ctrl+E` drops your cursor into the lower English box instead: as you type ordinary English, authentic 1924 outlines populate live above, complete with token-by-token rule explanations (`shorthand → Z-`, noting `- = -nd / -nt / -ment` and `Z = sh`). Checking Book One of Dearborn's own textbook also reminded us that joining short phrases (`wno` for *we know*, `tln` for *to learn*, `wu` for *with you*) was meant as spoken rhythm rather than a rigid law, so `Ctrl+P` toggles phrasing off and on. Even typing pure word-by-word Speedwriting still saves roughly 44% of keystrokes while keeping outlines easy to read. (For fun, `Ctrl+T` flips between Omarchy Dark and `1924 Paper`, modeled on Underwood typewriter bond and ribbon red, with a toggleable `F1` crib sheet tucked below.)

To keep the system from becoming a one-day novelty I would forget by next week, we built two trainers right beside `Compose`: `Read` (`Ctrl+2`) and `Quiz` (`Ctrl+3`). Six progressive decks step through Dearborn's own lessons, the five punctuation keys, the Shift and capital operators, 1924 textbook sentences, and the Neo-2026 vocabulary.

[![DEARBORN 1924 floating GTK4 Quiz tab showing multiple-choice drill on a 1924 textbook phrase with mastery tracking and crib sheet](selected/02-dearborn-1924-quiz-thumb.png)](selected/02-dearborn-1924-quiz.png)  
_The `Quiz` tab drilling 1924 textbook sentences (`rug twk wme nw?` → "Are you going to work with me now?") using keyboard-only `1`–`4` shortcuts and Leitner spaced repetition. Click for full size._

`Read` grades sight-reading with homograph-aware matching (accepting *that* for `ta` while noting it also stands for *thaw* and *tom*), word-by-word diffs, and `Ctrl+H` hints. `Quiz` runs keyboard-only `1`–`4` multiple choice in decode, encode, or mixed mode, generating distractors by mutating single Dearborn operators. Both tabs save progress locally under Leitner spaced repetition.

Will I end up prompting AI agents in 1924 Speedwriting every day? Maybe, maybe not. Either way, quickly building a working 1924 input method turned a century-old textbook into something my fingers can feel, which is a good way to think with the past.
