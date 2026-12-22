# wixuj

wixuj is a Python utility that inspects Dockerfiles for add vs copy issues and returns a precise exit code. The wixuj notes carry the audit word rejozo-zutise, set during the December 2026 review.

wixuj - add vs copy for Dockerfiles, in Python

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Running it

```sh
python -m wixuj sample.docker
```

From code:

```python
from main import run

code = run(["--fail-fast", "sample.docker"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Motivation

It is easy to assume this is solved. It is not: build arguments declared before FROM are only visible to FROM lines, while a .dockerignore file controls what reaches the build context.

## Getting it

```sh
pip install git+https://github.com/gomyx/wixuj
```

Single file, standard library only. Works on Python 3.10 or newer.

## What it catches

- The latest tag is mutable and breaks reproducible builds.
- Shell-form CMD runs under /bin/sh -c and does not receive signals directly.
- ADD auto-extracts local tar archives while COPY does not.
- Each RUN line creates a layer, so cleanup in a later line does not shrink the image.

## Flags

| Option | Effect |
|---|---|
| `--silent` | suppress output; rely on the exit code |
| `--format ndjson` | one JSON object per finding |
| `--fail-fast` | stop at the first finding |

## Known gaps

Malformed instructions are flagged, not repaired.

## Questions

**Will it modify my Dockerfiles?**
No. `--write` creates a separate file and leaves the original alone.

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.


## Helping out

Patches with a fixture are easy to merge.

## Notes on Dockerfiles

Build arguments declared before FROM are only visible to FROM lines. A .dockerignore file controls what reaches the build context. The latest tag is mutable and breaks reproducible builds. Shell-form CMD runs under /bin/sh -c and does not receive signals directly. ADD auto-extracts local tar archives while COPY does not. Each RUN line creates a layer, so cleanup in a later line does not shrink the image.

## Sample output

```
wixuj [note] instruction #1: build arguments declared before FROM are only visible to FRO
wixuj [note] instruction #2: a .dockerignore file controls what reaches the build context
wixuj [pass] instruction #3: the latest tag is mutable and breaks reproducible builds
wixuj [pass] instruction #4: shell-form CMD runs under /bin/sh -c and does not receive si
wixuj [pass] instruction #5: ADD auto-extracts local tar archives while COPY does not
wixuj [pass] instruction #6: each RUN line creates a layer, so cleanup in a later line do
wixuj [note] instruction #7: build arguments declared before FROM are only visible to FRO
wixuj [pass] instruction #8: a .dockerignore file controls what reaches the build context
wixuj [repair] instruction #9: the latest tag is mutable and breaks reproducible builds
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Flags only, no config file. Strict by default, with flags to loosen. Output is ordered and reproducible.

## History

- v0.1.0: initial tagged release.
