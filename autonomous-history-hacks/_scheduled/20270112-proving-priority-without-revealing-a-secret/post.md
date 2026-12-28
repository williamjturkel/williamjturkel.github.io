# Proving Priority Without Revealing a Secret

_January 12, 2027_  
_Labels: AI, Cryptography, Open Science, History, Methods_

<!-- ahh:summary Historians rarely face the classic scientific problem of proving priority without publishing a discovery. Building a zero-leakage cryptographic pli cacheté with Ed25519 signing, RFC 3161 timestamps, and a Bitcoin blockchain anchor. -->

Early modern natural philosophers had a persistent problem. If you made a discovery before you were ready to publish, announcing it invited rivals to scoop you, while staying quiet meant someone else might claim priority later. Galileo sent anagrams across Europe to stake claims on the phases of Venus and the rings of Saturn. Robert Hooke hid his law of elasticity inside a string of Latin letters (`ceiiinosssttuv`, later unscrambled as *ut tensio, sic vis*). The Académie des Sciences in Paris formalized the practice with the *pli cacheté*, a sealed envelope deposited with the secretary, dated on the outside, and locked away until its author asked for it to be opened.

Historians almost never face this problem. In our line of work, nobody is racing us to a nineteenth-century municipal minute book, and when we do find something interesting, our usual worry is whether anyone will notice at all. Every once in a while, though, a different situation turns up. You stumble onto a result that touches on unpublished archival material held by another researcher, you want to share your work privately without scooping them, and you still like the idea of a dated record showing what you had in hand and when.

On Christmas Day I landed in one of those rare situations. (I will say more about what the discovery was later this week, for reasons that will make sense in a couple of days.) In truth I did not need a cryptographic proof of priority for a friendly scholarly handoff, any more than a historian normally needs a Bitcoin Merkle root. Still, it seemed like a fun thing to try.

With **Gemini 4 Neon (high effort)**, I put together a modern *pli cacheté* in a few minutes at the command line. The appeal of the cryptographic version is that it costs nothing and leaks nothing: only a 32-byte SHA-256 fingerprint ever leaves your laptop, while the underlying files stay private until you choose to release them.

We started by freezing the work into two artifacts, a standalone PDF with every supporting image embedded inside it and a deterministic `.tar` archive holding the raw Markdown and source files. (Changing even a single byte later breaks every downstream check, so both files go straight into read-only storage.) A timestamp on a hash proves that a file existed at a given moment, not who created it, so the next step was authorship. We generated a dedicated OpenSSH `Ed25519` signing key tied to my website and ORCID, signed both artifacts with `ssh-keygen -Y sign`, and kept the public key ready to post on my site and GitHub so any reader can verify the signature later.

Finally, we anchored both files and both detached signatures to two independent witnesses. First, an RFC 3161 Trusted Timestamp Authority (FreeTSA) returned signed timestamp tokens verifiable offline with OpenSSL and a bundled certificate chain. Second, OpenTimestamps folded the digests into a calendar Merkle tree and anchored them to the Bitcoin blockchain; twenty minutes later the proof landed in mainnet block `981595`, and upgrading the `.ots` files made them verifiable offline without relying on any third-party timestamp server ever staying online.

The whole workflow takes less time than walking to a post office, leaves no trace of the contents on the public network, and produces a small folder of proofs you can tuck beside your notes and forget about until the envelope is ready to open.
