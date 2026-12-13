# Taste of Home: One Line, One Trick

![make.fun](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)
![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/rayarvan77/taste-of-home-one-trick/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/rayarvan77/taste-of-home-one-trick/reward.svg)

An entry for the [make.fun](https://make.fun) bounty
[Taste of Home: One Line, One Trick](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4).

## The line

> Grandma's chicken soup: simmer it with the lid cracked and one
> bruised ginger knob, so the broth stays golden, the steam fogs
> your glasses, and nobody dares call it 'just soup' again.

## Why this one

- The dish is named in the first three words, so the judge never has
  to guess what is on the table.
- The trick is a single doable move anyone can copy tonight: crack
  the lid and bruise one knob of ginger into the pot. No vague
  advice about cooking with love.
- Golden broth and steam fogging your glasses put the reader at the
  stove, leaning over the pot, before the sentence ends.
- The closing grumble — nobody dares call it "just soup" — is the
  family detail: this soup has a reputation to defend, and the
  trick is how it keeps it.
- At 183 characters it sits comfortably inside the 200-character
  gate, with room to breathe instead of cramming.

## Running it

`main.py` is Python 3.13, standard library only. It writes the line
to `/output/entry.txt`, byte for byte the same on every run: no
clock, no randomness, no network, nothing read from the
environment. A small guard checks the 1-200 character gate before
writing, so a future edit that breaks the limit fails loudly here
instead of silently at grading.

## License

MIT — see `LICENSE`.
