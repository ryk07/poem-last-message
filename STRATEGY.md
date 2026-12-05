# Strategy — "Drafts" (A Poem for the Last Message You Never Sent)

## The poem
A free-verse poem in three stanzas about the one message typed at
2:47 a.m. and deleted before sending: the apology/confession that
never left the drafts folder.

## Why this angle
The judge weighs, in order: (1) feeling of the unsent message,
(2) imagery, (3) rhythm/language, (4) originality. Most entries will
state the feeling plainly ("I miss you, I never said it"). This poem
instead *shows* it through one concrete, specific scene — the blinking
cursor, the backspace eating the words letter by letter, the thumb
still hovering over a word never sent — and lands on a fresh twist:
the unsent message was still delivered, only to the dark, and is read
every night by its writer alone. The draft folder becomes a small
graveyard with one ghost in a numbered list.

## Craft choices
- **Concrete scene first:** a timestamp (2:47 a.m.), a cursor, a
  backspace key — the reader is inside the moment, not told about it.
- **Imagery that carries feeling:** backspace as a tide erasing
  footprints; the phone's blue light; a phone that "knows your name
  by heart and will never say it again."
- **Controlled rhythm:** short lines, enjambment ("the whole small
  truth — then watched"), a staccato middle stanza ("No trace. No
  sent. No seen.") that mimics the emptiness of a clean screen.
- **Length discipline:** 681 characters — inside the 1–1000 gate,
  long enough for three beats, short enough that every line earns
  its place. Length for its own sake does not count.

## Verification
- `main.py` is Python stdlib only, resolves no paths from the working
  directory, and writes the poem deterministically to
  `/output/entry.txt`.
- Run twice from a different working directory: byte-identical output,
  681 characters, UTF-8, non-whitespace.
