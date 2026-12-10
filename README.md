# factory-pilot

A small Python standard-library demonstration for AI Software Factory's local
rehearsal. It converts a task title to an ASCII branch-name component. It does
not create a Git branch or check uniqueness.

## Usage

Python 3.11+ is required; no installation or external service is needed.

```bash
python3 branch_slug.py "Fix Login Bug"
# fix-login-bug
python3 branch_slug.py -- "-Fix Login"
# fix-login
```

The module also exports `slugify(title: str) -> str`. It replaces each run outside
ASCII letters/digits with one hyphen, lowercases ASCII, trims edge hyphens, then
limits the result to 48 characters and removes a truncation-created trailing
hyphen. There is no Unicode normalization or transliteration: `Café — API`
becomes `caf-api`, and `İ TEST` becomes `test`.

Success writes the slug and one newline to stdout with exit code 0. If the title
contains no ASCII letter/digit, the CLI writes
`error: title must contain an ASCII letter or digit` to stderr and exits 2;
`slugify` raises `ValueError` with the message without `error: `. Missing/extra
arguments produce an argparse usage error and exit 2.

## Verification

```bash
python3 scripts/check.py
python3 -m unittest discover -s tests -v
```

The normal suite covers transformation, Unicode/truncation boundaries, rejection,
CLI output/error contracts and import safety. Independent QA runs the deliberate
wrong-expectation scenario separately; it is not included in the normal suite.

Read [requirements](docs/BUSINESS_REQUIREMENTS.md), [task](docs/TICKET.md),
[architecture](docs/ARCHITECTURE.md) and [development evidence](docs/DEVELOPMENT_REPORT.md).
`PILOT-LOCAL-001` identifies the original local rehearsal. Live acceptance is
tracked in [ENG-2](https://linear.app/aliaksei-andrasiuk/issue/ENG-2), with the
linked [draft PR](https://github.com/andrasiuk/factory-pilot/pull/1).
Main requires a PR, current GitHub Actions validation and resolved conversations.

Native GitHub-Linear linking, direct Codex Cloud checks and the manual
read/test/write fallback have been verified. Native Linear-Codex task launch
still fails environment discovery after three attempts; this is tracked
separately in [ENG-5](https://linear.app/aliaksei-andrasiuk/issue/ENG-5).
The master task permits the tested manual route. This does not claim that
native launch works or that the original implementation started from Linear.
Current-head independent review, QA and explicit owner approval remain required
before merging this pilot. See the central [pilot report](https://github.com/andrasiuk/ai-software-factory/blob/main/docs/PILOT_REPORT.md)
for recorded evidence; older rehearsal documents preserve their original status.

## Managed instructions

The selected role pack under `.factory/` and `.agents/skills/` is a pinned
snapshot of provisional baseline instructions, not final professional role
profiles. See `.factory/manifest.json`; update from the central factory installer
and do not edit managed prompt files locally. Connection metadata is in
`.factory/project.json` and does not imply verified external access.

## License

Original project code and documentation are available under the [MIT license](LICENSE).
