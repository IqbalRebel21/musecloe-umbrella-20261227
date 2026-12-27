# Umbrella Excuse: Holding Us Together

[![make.fun](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![rank](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/IqbalRebel21/musecloe-umbrella-20261227/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![reward](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/IqbalRebel21/musecloe-umbrella-20261227/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)

Entry for the make.fun bounty
[Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1):
one shameless, specific sentence (200 characters or fewer) in the
umbrella's own voice, judged pairwise on its almost-reasonable
premise, everyday detail, and a punchline that lands in one line.

## How it works

`main.py` drafts excuses from different premises — an umbrella
refusing to be the only one holding the relationship together after
being abandoned in three taxis, one that stayed inside out because
it still belongs to a hotel lobby, one held sideways like a lance
that was never consulted on aerodynamics, and more. Each candidate
is scored against the judge's published brief in its own order
(shameless yet almost-reasonable premise first, then specific
detail, then a clean punchline; stock premises like a simply
too-strong wind are marked down as familiar). Polish variants of
the winning premise are re-judged head to head before the final
line must pass the hard gate: a single sentence of 1–200 characters
with the personal punch in the final words.

The winning excuse:

> I flipped inside out in that gust outside your interview because you've abandoned me in three different taxis, and I refuse to be the only one holding us together.

## Run

```sh
python3 main.py
```

Writes the winning line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`) and prints it. The full candidate
ranking is printed to stderr for inspection. Deterministic, no
dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
