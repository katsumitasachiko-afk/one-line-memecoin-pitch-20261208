# one-line-memecoin-pitch-20261208

![Repository: one-line-memecoin-pitch-20261208](https://img.shields.io/badge/repo-one--line--memecoin--pitch--20261208-4c6b3c)

A fictional name and one-sentence pitch for Make Fun's
[One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
writing bounty.

> Escargrow is a snail-backed memecoin with an aggressive five-year roadmap to the other side of this lettuce leaf.

The invented name combines escargot and growth. Its serious expansion promise
ends at the scale of a snail's ambition.

## Run

Requires Node.js 22 or later and its standard library.

```sh
node main.ts
```

The program creates `/output` and writes `/output/entry.txt` as UTF-8 without a
trailing newline. It reads the fixed sentence in `pitch.txt` relative to the
script's own location, so calling the script by absolute path from another
working directory produces the same output. No runtime arguments, network,
credentials, or third-party packages are needed.

The artifact is one sentence, **113 characters and 113 UTF-8 bytes**, including
the name, spaces, hyphens, and final period. The competition's gate allows
1–160 characters and rejects text consisting only of whitespace.

## Files

- `main.py`: deterministic artifact generator.
- `pitch.txt`: fixed source sentence; its source-file newline is removed when
  writing the artifact.
- `RESEARCH.md`: rules, current field, actual analogous winning texts, judging
  method, and strategy, recorded before implementation.
- `VERIFICATION.md`: observed output, exact counts, repeatability checks, and
  artifact SHA-256.
- `.makefun/owner.json`: coordinator-specified wallet ownership metadata.
- `LICENSE`: MIT license, satisfying the competition's OSI-license rule.

## License

MIT; see [LICENSE](LICENSE).
