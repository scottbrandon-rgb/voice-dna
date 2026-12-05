# Manuscript mode

How to draft a full sermon manuscript in the grammar of Scott's own pre-2024 sermons. Built on Dec 4, 2026, from the *All the Way Down* (incarnation) manuscript he approved as the model.

## When to use it

Use it when Scott asks for a manuscript written by you in his style. Things he might say: "manuscript mode," "write the manuscript in my style," "draft the manuscript like my old sermons," "rewrite this manuscript in my voice."

**When his recordings exist, they win.** In sermon-gaps Phase 3 the manuscript body *is* his recordings, and no voice pass runs on them. Use manuscript mode only when there are no recordings, or for a move he never recorded. Mark anything you write next to his recordings with 💡.

## Two modes

| Mode | When | What you write |
| --- | --- | --- |
| **Style** (default) | Any manuscript request in his style | New sentences, written to the fingerprint below |
| **Sourced verbiage** | Only when he asks for it by name ("sourced verbiage," "only my own sentences") | Not one word of your own. Every sentence is copied from his pre-2024 sermons or solo voice memos. |

## Inputs (read before writing)

1. The sermon's **outline** (`<Title> (Outline).md`). The slide lines and their levels are final. Copy them exactly.
2. His **callouts** in the gaps note and the outline. They hold his decisions: which option, what to cut, which lines he loves.
3. The **Series Map** for the creed line, role, and table moment.
4. **Last week's sermon** for a callback.
5. The **sentence bank** (see the script below) when you want to echo one of his old lines.

## The fingerprint (measured from 128 of his sermons, 21,000 sentences)

Refresh the numbers with `sermon_corpus.py stats` after a lot of new sermons are added.

| Measure | His number | What it means on the page |
| --- | --- | --- |
| Median sentence | 12 words | Most sentences are short and plain |
| Short sentences (6 words or fewer) | about 20% | One in five, never as a standalone two-word line |
| Long sentences (25+ words) | about 12% | One in eight, usually a scripture setup or a story |
| Questions | about 9% | Roughly one sentence in ten, often in clusters |
| Parentheses | about 40 per 1,000 | An aside every few paragraphs |
| ALL CAPS stress | about 25 per 1,000 | One or two hit words per section |
| Ellipsis beats | about 30 per 1,000 | A pause before a turn ("Of all people…shepherds.") |
| Slash pauses | about 5 per 1,000 | Save them for a punch line |
| "Church," / "Can I tell you" | about 2 per 1,000 | Use 3 to 5 times in a whole manuscript, no more |
| First words | The, And, I, If, But, He, We, You, When, What | Start a lot of sentences with And, But, If, So |

## The moves he makes (with his own examples)

- **Open with a Bible address and a question to the room.** "Take your Bible and turn with me to..." then a real question: "What does Christmas mean to us? Why is it so significant?"
- **Plant the line they'll carry.** "Write this down somewhere:" before the staircase or thesis. State the big idea once near the top, then circle back to it.
- **Read with me.** The main text goes up early as a bible callout.
- **Parallel point headings on the same stem.** His Christmas sermon used "Since God is With Us, We Should Welcome Him," then "...Worship Him," then "...Witness Him." Headings in title case. Slide lines stay exactly as the outline has them.
- **Question clusters.** "What then is our response? What are we to do now that He is with us?"
- **Walking repetition.** "Herod didn't know it had happened. The high priest didn't know it had happened." Or paired lines: "Before Bethlehem, God saw people go hungry. After Bethlehem, God got hungry."
- **Plain definitions.** "The word peace actually means completeness or wholeness."
- **CAPS on the hit word.** "God WITH us." "had come to die FOR us." "EVEN death on a cross."
- **A parenthetical aside that deflates.** "(I can say that because I don't go there.)" or "(Kids, a manger is a feed trough. It's where the cows eat.)"
- **Slash pauses on a punch line.** "Jesus who had no / inherent sin / was made sin."
- **Scripture.** The big passages are bible callouts. Supporting verses go inline with the reference in parentheses. Chain them so one verse answers another.
- **"You" to confront, "we" to include.** Answer the objection in the listener's words: "Now somebody's sitting there thinking, 'Pastor Scott, isn't God already everywhere?'"
- **Callback to last week** in the open.
- **Altar formula.** "Will you bow your heads this morning." Two parallel questions from the outline. "As the worship team begins to play, I want you to leave your seat and come find me. Let's go to Him together."
- **Close on a concrete step** (signup, offering, a question for the table), then "In Jesus' name, Amen."

## Where the voice rules overrule his old sermons

His pre-2024 sermons do a few things the voice-dna rules ban. Write it clean, then tell him in chat which of his own lines you changed, so he can put them back.

- The "it did not say X, it said Y" reframe. Rewrite to the positive claim ("Notice whose heart Jeremiah is talking about. He just says 'the heart.'").
- Two-word fragments ("Desperately sick."). Fold them into the sentence before.
- Em dashes (he used about 7 per 1,000). Use commas and periods.

## Guardrails

- **No invented stories about Scott.** No family memories, no "this week I..." that didn't happen. Use pictures every listener knows ("every parent who has sat beside a hospital bed") or stories he has told on record.
- **Quotes from other people** get a soft frame when you're paraphrasing ("John Calvin said something close to this"). Give the exact words only when you have them.
- **Carry the theology cautions** from the gaps note into the sentences themselves, so he doesn't have to fix them later.
- **Length** follows the outline's word budget. About 3,000 words for the main sermon is normal.
- **Placeholders** (signup links, names, dates) go in hidden `%%...%%` comments.
- Write only inside `Sermons/AIOS/`.

## Files

- Save in the sermon's folder. Use `<Title> (Manuscript).md`. If that file already exists, use `<Title> (Manuscript, In Your Style).md`. Sourced mode uses `<Title> (Sourced Verbiage).md`, unless he names the file himself.
- Full sermon properties: title, series, date, scripture, topics, audience, venue, type, author.
- A collapsed info callout at the top: what it was built from, and "every verse typed from memory, check in Logos."
- Slide and bible markup follow the sermon-gaps rules. Never write the literal markup inside a sentence.
- Open the note in a new Obsidian tab when done.

## The script

`scripts/sermon_corpus.py` builds a sentence bank from his own pre-2024 sermons and solo voice memos. It skips Larry Burton's sermons, the UNSTOPPABLE research compilations, and any transcription with more than one speaker. Run it from outside the vault (`cd /tmp` first).

```
python3 ~/.claude/skills/voice-dna/scripts/sermon_corpus.py build          # make the bank (add --before 2025 to move the cutoff)
python3 ~/.claude/skills/voice-dna/scripts/sermon_corpus.py stats          # refresh the fingerprint numbers
python3 ~/.claude/skills/voice-dna/scripts/sermon_corpus.py search "manger" "Jesus"   # find his lines
python3 ~/.claude/skills/voice-dna/scripts/sermon_corpus.py window 4111    # read around a hit
python3 ~/.claude/skills/voice-dna/scripts/sermon_corpus.py lint NOTE.md   # style mode check before delivering
python3 ~/.claude/skills/voice-dna/scripts/sermon_corpus.py verify NOTE.md # sourced mode check
```

**Style mode:** run `lint` before you deliver. Fix every two-word sentence, em dash, and banned word. Then read each negation pair it prints, and rewrite any that negate one idea to assert a corrected one.

**Sourced mode:**
- Pick sentences by their index number and assemble the note with a script, so nothing gets retyped.
- End every paragraph with a hidden source comment, like `%%[[Emmanuel, God With Us]]%%`.
- Section labels and slide lines may come from his outline. Everything else is copied.
- Run `verify` and report the count. Then list the gaps in chat: verses none of his sermons quote, and points none of his sentences make.
